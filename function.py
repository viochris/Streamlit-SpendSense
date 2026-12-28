# ==============================================================================
# 0. REQUIRED LIBRARIES & DEPENDENCIES
# ==============================================================================
# --- Standard Libraries ---
import datetime
import json
import time

# --- Third-Party Utility Libraries ---
import gspread
import numpy as np
import pandas as pd

# --- Web Dashboard Framework ---
import streamlit as st


# ==============================================================================
# 1. GOOGLE SHEETS AUTHENTICATION & SETUP
# ==============================================================================
# Retrieve raw GCP service account JSON string from Streamlit secrets and parse it.
raw_json_string = st.secrets["files"]["gcp_json"]
credentials = json.loads(raw_json_string)

# Authenticate with Google Sheets API and open the main spreadsheet.
gc = gspread.service_account_from_dict(credentials)
sh = gc.open("Report")

# Initialize target worksheets for expense and income storage.
ws_expense = sh.worksheet("Expense")
ws_income = sh.worksheet("Income")


# ==============================================================================
# 2. STATE MANAGEMENT FUNCTIONS
# ==============================================================================
def init_state():
    """
    Initializes Streamlit session state variables to prevent KeyErrors on startup.
    """
    # Chat conversation log between User and AI.
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Placeholder for OCR or camera scan results.
    if "scanned_data" not in st.session_state:
        st.session_state.scanned_data = None

    # Singleton LLM instance to avoid reloading on every rerun.
    if "llm" not in st.session_state:
        st.session_state.llm = None

    # Context/history storage for the LangChain agent.
    if "agent_memory" not in st.session_state:
        st.session_state.agent_memory = None


def reset_state():
    """
    Performs a full session state reset, clearing chat history, agent memory,
    the LLM instance, and the agent executor so the session starts fresh.
    """
    st.session_state.messages = []
    st.session_state.agent_memory = None
    st.session_state.llm = None

    # Safely remove 'agent_executor' so the agent is rebuilt with fresh settings.
    st.session_state.pop("agent_executor", None)

    st.toast("System state has been fully reset!", icon="🔄")


def change_on_upload():
    """
    Callback triggered when a new image is uploaded or captured.
    Resets 'scanned_data' to None to clear previous OCR results.
    """
    st.session_state.scanned_data = None


# ==============================================================================
# 3. DATA SUBMISSION FUNCTIONS
# ==============================================================================
def send_expense(datetime, place_name, category, total):
    """
    Formats and appends a new expense record to the 'Expense' worksheet.

    Parameters:
    - datetime: Datetime object to be formatted as a string.
    - place_name: String, converted to Title Case.
    - category: String, expense category.
    - total: Integer/Float, amount spent.
    """
    if datetime and place_name and category and total:
        datetime = datetime.strftime("%Y-%m-%d %H:%M:%S")
        ws_expense.append_row([datetime, place_name.title(), category, total])


def send_income(datetime, from_where, category, total):
    """
    Formats and appends a new income record to the 'Income' worksheet.

    Parameters:
    - datetime: Datetime object to be formatted as a string.
    - from_where: String, source of income (converted to Title Case).
    - category: String, income category.
    - total: Integer/Float, amount received.
    """
    if datetime and from_where and category and total:
        datetime = datetime.strftime("%Y-%m-%d %H:%M:%S")
        ws_income.append_row([datetime, from_where.title(), category, total])


# ==============================================================================
# 4. DATA RETRIEVAL FUNCTIONS
# ==============================================================================
def get_expense():
    """
    Fetches all expense records from the 'Expense' worksheet and returns a DataFrame.
    """
    df = pd.DataFrame(columns=["DateTime", "Place Name", "Category", "Total"])

    # Row count > 1 indicates header plus at least one data row exists.
    if len(ws_expense.col_values(1)) > 1:
        data = ws_expense.get_all_records()
        df = pd.DataFrame(data)
    else:
        st.info("No Report for Expense")

    # Convert string timestamps to datetime objects for analysis.
    df["DateTime"] = pd.to_datetime(df["DateTime"])

    return df


def get_income():
    """
    Fetches all income records from the 'Income' worksheet and returns a DataFrame.
    """
    df = pd.DataFrame(columns=["DateTime", "Place Name", "Category", "Total"])

    # Row count > 1 indicates header plus at least one data row exists.
    if len(ws_income.col_values(1)) > 1:
        data = ws_income.get_all_records()
        df = pd.DataFrame(data)
    else:
        st.info("No Report for Income")

    # Convert string timestamps to datetime objects for analysis.
    df["DateTime"] = pd.to_datetime(df["DateTime"])

    return df


# ==============================================================================
# 5. DATA UPDATE & BACKUP FUNCTIONS
# ==============================================================================
def send_update(edited_df, type_name):
    """
    Handles safe updates to Google Sheets with Auto-Backup and Rollback.

    Args:
        edited_df (DataFrame): The modified data from Streamlit Data Editor.
        type_name (str): The target sheet name ("Income" or "Expense").
    """
    required = edited_df[["DateTime", "Place Name", "Category", "Total"]]
    if required.isna().any().any() or (required.astype(str) == "").any().any():
        st.error("⚠️ Some rows are incomplete. Fill in every column or delete the empty row.")
        return False

    # Initialize main and backup worksheet connections.
    ws_main = sh.worksheet(type_name)
    ws_backup = sh.worksheet("Backup")

    # --- Step 1: Auto-Backup (Safety First) ---
    try:
        old_data = ws_main.get_all_values()
        ws_backup.clear()

        if len(old_data) > 0:
            ws_backup.append_rows(old_data)
            time.sleep(1)  # Pause to prevent API rate limiting
    except Exception as e:
        # Abort immediately if backup fails to prevent data loss.
        st.error(f"Backup Failed: {e}")
        return False

    # --- Step 2: Main Update Execution ---
    try:
        ws_main.clear()

        # Upload column headers.
        ws_main.append_row(edited_df.columns.tolist())

        # Convert all values to string to avoid JSON serialization errors (e.g., Timestamp).
        clean_df = edited_df.astype(str)
        body_data = clean_df.values.tolist()

        # Upload data in batches of 1000 rows for API stability.
        total_data = len(body_data)
        if total_data > 0:
            for i in range(0, total_data, 1000):
                chunk = body_data[i:i + 1000]
                ws_main.append_rows(chunk)
                time.sleep(1)

        # Clear backup after a successful update and refresh the UI.
        ws_backup.clear()

        st.success(f"✅ Successfully updated {type_name}!")
        time.sleep(1)
        st.rerun()
        return True

    # --- Step 3: Emergency Restore (Rollback) ---
    except Exception as e:
        st.error(f"⚠️ Update Error: {e}. Restoring previous data...")

        backup_data = ws_backup.get_all_values()
        ws_main.clear()

        # Restore original data in batches of 1000 rows.
        if len(backup_data) > 0:
            for i in range(0, len(backup_data), 1000):
                chunk = backup_data[i:i + 1000]
                ws_main.append_rows(chunk)
                time.sleep(1)

        ws_backup.clear()
        return False
