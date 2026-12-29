# 💸 SpendSense | AI Personal Finance Tracker

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/App-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/AI-Gemini%202.5%20Flash-8E75B2?logo=googlegemini&logoColor=white)
![LangChain](https://img.shields.io/badge/Agent-LangChain-1C3C3C)
![Google Sheets](https://img.shields.io/badge/Database-Google%20Sheets-34A853?logo=googlesheets&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://app-spend-sense.streamlit.app/)

## 📌 Overview

**SpendSense** is a web application for recording and understanding personal income and expenses. You can type a transaction by hand or let Google Gemini read it from a photo of a receipt, and every record is saved to a Google Sheets spreadsheet that acts as a simple database. The same data then feeds a dashboard, a comparison view, an editable table, and a chat assistant that answers questions about your money. The application is built entirely with Streamlit, so everything happens in the browser. A sidebar menu switches between recording income, tracking expenses, the dashboard, the comparison view, data management, and the assistant.

The project was built to make daily bookkeeping less tedious. Instead of copying figures from paper into a spreadsheet and building charts yourself, you can capture a receipt, check the extracted values, and see the effect on your totals right away. Amounts are shown in Indonesian Rupiah, and the default transaction time follows Western Indonesia Time (UTC+7). When you open a form, the current date and time are filled in for you, and you can change them if you are recording something that happened earlier in the week or in a previous month.

🔗 **Try it live** at [app-spend-sense.streamlit.app](https://app-spend-sense.streamlit.app/). The demo is connected to one shared spreadsheet that contains sample data, so anything you add, change, or delete there is visible to other visitors. Please do not enter personal or sensitive information. Because the hosted app uses the quota of a single Gemini key, scanning and chatting may be temporarily unavailable after heavy use, while the screens that only read and write the spreadsheet keep working.

---

## ✨ Key Features

* 📸 **Receipt scanning.** Upload an image or take a photo, and Gemini reads the merchant name, the category, and the total amount. You can correct any value before saving, which matters because a blurry or unusual receipt can be read incorrectly. The transaction date is filled with the current time and can be changed in the form. If the picture is not recognized as a receipt, or is too blurry to read, the app shows a message asking for a better image. Nothing is stored until you press the save button, so a wrong reading can be discarded.
* 🧾 **Proof of income scanning.** The income screen works in the same way for documents such as transfer screenshots or payslips. It suggests the payer, one of the income categories, and the amount, and you confirm the result before it is stored. Its categories are different from the expense categories, because money received from a salary or a client needs other labels than money spent on food or transport. The saved record goes to the Income worksheet.
* 📝 **Manual entry.** Both income and expenses can be typed directly through a short form with a date, a name, a category, and a total. This is the quickest option for small cash payments that have no receipt, and it does not use any AI quota. The forms start with example values, such as a store name for expenses and Office for income, so remember to replace them. A name and a total other than zero are needed before a record is accepted.
* 📊 **Dashboard.** View one month or a whole year, with total income, total expense, net balance, transaction tables, trend charts, category pie charts, and the most frequent places and income sources. A refresh button reloads the latest data from the spreadsheet. The current month and year are selected first when data for them exists. Short insight messages also name the category with the largest share, so you can see the main pattern without reading every row of the tables.
* 🆚 **Comparison.** Put several months of one year on the same daily chart, or compare different years month by month. You can switch between expenses and income, which helps to see whether spending is rising or falling. In the monthly view you choose one year and any of the recorded months, while the yearly view lets you select several years. The chart updates as soon as the selection changes, without saving or exporting anything.
* ✏️ **Data management.** Edit, add, or remove rows in a table and save the result back to the spreadsheet. A backup is made before writing, the previous data is restored if the update fails, and rows that are incomplete are rejected. Income and expenses have their own tabs, each with its own save button, so you save only the table you have changed. Saving replaces the content of that worksheet with exactly what the table shows at that moment.
* 💬 **Ask AI.** Ask questions in Indonesian or English, such as your total spending per category, and a LangChain Pandas agent calculates the answer from your data. It can also draw a chart with Matplotlib that you can download as an image. The steps that the agent runs are displayed while it works, which lets you check how a number was obtained. The conversation is remembered during the session, so you can ask a follow-up question about an earlier answer.

---

## 🎯 Problem and Solution

### 🤔 Why This Project Exists
SpendSense was made to show how a small finance tracker can be built by combining tools that already exist. A spreadsheet is a familiar place to keep records, a vision model can read the text on a receipt, and a language model agent can turn a question into a calculation. Putting them behind one web interface removes several manual steps between spending money and understanding where it went.

It also serves as a learning and portfolio project. It covers form handling, image understanding, reading and writing a cloud spreadsheet, data grouping with Pandas, interactive charts, and an AI agent, all in one application that a visitor can try in the browser without installing anything on their own computer.

### 🧩 The Problem
Many people intend to track their spending but stop after a few days. Receipts pile up, typing every purchase feels like a chore, and a long spreadsheet does not easily show where the money went. The result is that the habit is dropped just when it could start to be useful, because a few weeks of records say little about how money is usually spent over a month or a year.

A second difficulty appears even when the records exist. Raw rows do not answer everyday questions such as which category takes the most money, whether this month is higher than the last one, or how much is left after income and expenses. Answering them by hand means filtering, adding, and drawing charts again every time.

### 💡 How Far the App Solves It

| Problem | Solved? | How the app handles it | Why it helps |
| :--- | :--- | :--- | :--- |
| Typing every receipt takes time | Partly | Gemini suggests the merchant, category, and total from a photo | You check and confirm instead of typing everything. The date still needs your attention |
| Small cash purchases have no receipt | Yes | A short manual form | A record takes only a few fields |
| Records are scattered | Yes, if you record them here | Everything goes to one Google Sheets file | There is a single place to look, and you can open it yourself |
| Hard to see where money goes | Yes | Category pie charts, rankings, and insight messages | Grouping and percentages are calculated for you |
| Hard to compare periods | Yes | Monthly and yearly comparison charts | Periods are drawn on the same axis |
| Mistakes in saved data | Yes | An editable table with backup and restore | Wrong rows can be fixed or removed without opening the spreadsheet |
| Questions the charts do not cover | Partly | The Ask AI agent writes Pandas code | It is flexible, although the answer should be checked |
| Forgetting to record | No | There are no reminders or bank connections | The habit of recording still depends on you |
| Controlling or limiting spending | No | There are no budget targets or alerts | The app informs you, and the decision stays with you |

SpendSense therefore reduces the effort of recording and reviewing money, but it does not manage money on its own. It cannot know about transactions that were never entered, and it is not a substitute for professional financial advice.

---

## 📖 User Guide
Choose a screen from **Navigation Mode** in the sidebar. The six screens share the same spreadsheet, so a record saved on one screen is available on the others the next time they load the data. The sections below explain what each screen is for, how to use it, and how to read what it shows.

### 💸 Track Expense
**Purpose.** This screen records money that you spend. It offers two tabs, one that reads a receipt with AI and one for typing the details yourself. Both end with a new row in the `Expense` worksheet, so you can mix the two methods freely depending on whether you have a receipt.

**Scanning a receipt**
1. Open **Scan Receipt**, then upload a JPG, PNG, or WEBP image, or tick **Enable Camera Input** and take a photo. If both exist, the uploaded file is used.
2. Press **Process Image** and wait for Gemini to read it. A message appears instead if the picture is not a receipt, is too blurry, or the reply cannot be read.
3. Check the date, place, category, and total in **Verify & Edit Details**. After changing anything, press **Confirm Details**, because values inside a form are only applied when it is submitted.
4. Read the preview and press **Save to Google Sheets**.

**Manual entry.** Open **Manual Entry**, set the date and time, type the place, choose a category, enter the total, and press **Submit Expense**. The record is saved immediately, without a separate preview. If the place is empty or the total is zero, a warning is shown and nothing is written.

**Reading the result.** A success message means the row was sent to the spreadsheet. The app capitalizes the first letter of each word in the place name, so "toko coba" is stored as "Toko Coba". Pressing the save button twice creates two rows, which you can remove later on the Manage Data screen.

### 💰 Record Income
**Purpose.** This screen records money that you receive and is the first screen shown when the app opens. It works like the expense screen, with a **Scan Proof** tab for transfer screenshots or payslips and a **Manual Entry** tab. The rows are stored in the `Income` worksheet, separate from expenses.

**How to use it.** For a scan, upload or photograph the proof, press **Process Image**, correct the payer, category, and amount, press **Confirm Details**, and then save. For manual entry, fill in the date received, the source, the category, and the total, then press **Submit Income**.

**Reading the result.** The success message confirms that the income was saved. The source you type becomes the name used in the ranking of income sources, so write the same payer the same way each time. Otherwise the dashboard treats two spellings as two different sources.

### 📊 Dashboard Analytics
**Purpose.** The dashboard summarizes one period, so that you can see how much came in, how much went out, and on what. It reads both worksheets every time it loads, and the **Refresh Data** button reloads them after you change the spreadsheet directly.

**How to use it.** Pick **Monthly** to study one month day by day, or **Yearly** to study one year month by month. Then choose the month and year. Only periods that exist in your records appear in the lists, and the current month and year are selected first when they are available.

**Reading the numbers and tables**
* **Total Income** and **Total Expense** are the sums for the selected period. The **Net Balance** is income minus expense, so a negative value means that you spent more than you received in that period.
* **Transaction Details** lists the individual records behind those totals. If a total looks surprising, check these tables first for a duplicate row or an extra zero, and correct it on the Manage Data screen.

**Reading the charts**
* The bar chart compares the two totals side by side. A large gap in favour of income means that money is left over for the period.
* The trend chart shows one line for income and one for expense. A peak marks a day or month with large transactions. Days without a record have no point, and the line simply connects the neighbouring points.
* The pie charts show the share of each category. The insight below each chart names the largest one and its percentage, which is usually the first place to look if you want to spend less.
* **Top 3 Most Visited Places** and **Top 3 Income Sources** are ranked by how often a name appears, not by the amount of money. A cheap shop that you visit daily can therefore rank above an expensive one.

### 🆚 Compare Trends
**Purpose.** This screen puts periods next to each other to show whether spending or income is changing. It is useful for questions that a single month cannot answer, such as whether the end of the month is usually more expensive.

**How to use it.** First choose **Expense** or **Income**. Then choose **Monthly** to compare months within one year, or **Yearly** to compare different years. Select the months or years that you want. Up to the first three months or two years are preselected.

**Reading the chart.** Each colour is one month or one year. In the monthly view the horizontal axis is the day of the month, and in the yearly view it is the month name. A line that sits higher means larger amounts at that point. A period with very few records gives only a few points, so avoid drawing strong conclusions from it.

### ✏️ Manage Data
**Purpose.** Here you can correct mistakes without opening Google Sheets. The **Income** and **Expense** tabs each show every stored row in an editable table.

**How to use it.** Click a cell to change it, use the empty row at the bottom to add a record, or select rows and delete them. Press **Save to Google Sheets** under that tab when you are done. Changes that are not saved are not written to the spreadsheet.

**What happens when you save.** The app first rejects the table if any of the four columns is empty. It then copies the current worksheet to `Backup`, replaces the worksheet with the content of the table, and clears the backup when the update succeeds. If writing fails, it tries to restore the earlier rows. Saving replaces the whole worksheet, so avoid saving while someone else is adding records.

### 💬 Ask AI
**Purpose.** The assistant answers questions about your own records in ordinary language. It is meant for questions that the fixed charts do not cover, such as totals for a combination of categories or a short comment on your spending.

**How to use it.** Make sure that both worksheets contain at least one record, type a question in the box at the bottom, and press Enter. The steps are displayed while the agent works. Press **Reset AI & Chat Memory** after adding new data, or when the answers become confused.

**Example questions**
* Berapa total pengeluaran saya per kategori?
* Buatkan bar chart pengeluaran per kategori
* What is my net balance for December 2026?
* Beri saran dari kategori pengeluaran terbesar saya

**Reading the answer.** Read the period and the categories mentioned in the reply, because a question without a date may be answered using all records. Open the calculation step to see which code was run. Advice from the assistant is a general suggestion based only on these records, and it does not know your plans, debts, or other accounts.

---

## 📷 Screenshots

### 🏡 Home
![Home](assets/home_ui.png)
*The sidebar holds the navigation menu, and the app opens on the income screen. From here you can switch to expenses, the dashboard, the comparison view, data management, or the AI assistant. The title and a short welcome message stay at the top of the page, while the area below changes according to the menu that you select, so the navigation is always in the same place. Choose an entry in the dropdown at any time to move to another screen.*

### 📸 Receipt Scan
![Receipt scan](assets/expense_scan.png)
*A sample receipt has been read as Indomaret, category Food, with a total of 57500. Every field stays editable, so you can check the result against the paper before saving it. The sample image is included in the repository, so you can repeat this example yourself. A preview of the confirmed values is shown below the form, followed by the button that saves them to Google Sheets.*

### 💸 Manual Expense
![Manual expense](assets/expense_manual.png)
*The manual form records an expense with its date, merchant, category, and amount. Submitting the form adds one new row to the Expense worksheet. The category is chosen from a fixed list, which keeps the records consistent and makes the grouping in the dashboard meaningful. A short confirmation message appears after the data has been sent to the spreadsheet. The values shown here are an example of a small daily purchase.*

### 💰 Manual Income
![Manual income](assets/income_entry.png)
*Income is recorded in a similar form, with its own set of categories such as Salary, Allowance, or Freelance. The record is stored in the Income worksheet. Keeping income separate from expenses allows the dashboard to calculate the net balance for a period. The name of the person or organization is stored with each record, so the most frequent sources can be ranked later. The date can be changed when the money arrived on an earlier day.*

### 📊 Dashboard Summary
![Dashboard summary](assets/dashboard_summary.png)
*The monthly view for December 2026 shows Rp 2,900,000 of income, Rp 418,000 of expenses, and a balance of Rp 2,482,000, followed by the two transaction tables. These figures come from sample data. The delta indicators below the numbers show money going out in red and a positive balance in green. Changing the month, the year, or the view mode recalculates every value on the page from the stored records.*

### 📈 Dashboard Charts
![Dashboard charts](assets/dashboard_charts.png)
*A bar chart compares total income with total expense, and a line chart shows how both move across the days of the month. Pie charts and rankings follow further down the page. Hovering over a point reveals its exact value, and the chart tools let you zoom or download an image. In the yearly view, the line chart groups the values by month instead of by day. Both charts follow the month or year that is selected at the top of the page.*

### 🆚 Comparison
![Comparison](assets/comparison.png)
*Daily expenses of November and December are drawn on the same chart. Days with high spending stand out, which makes it easier to compare the two months. The horizontal axis shows the day of the month, so the same date in different months lines up. Switching the first menu to Income draws the same kind of comparison for the money that you received. The legend on the right identifies which color belongs to which month.*

### ✏️ Manage Data
![Manage data](assets/manage_data.png)
*The stored records appear in an editable table with separate tabs for income and expenses. Changes are only written to the spreadsheet after you press the save button. You can change a value by clicking its cell, add a row at the bottom, or select rows and delete them. If any of the four columns is left empty, the app explains the problem and does not write to the spreadsheet.*

### 💬 Ask AI
![Ask AI](assets/ask_ai.png)
*The assistant answers a question about total spending per category and shows the calculation step that it ran. The answer can be opened and inspected. The figures in the reply are calculated from your own records and not typed from memory by the model, although it is still worth comparing an important total with the dashboard or the spreadsheet. The reply is written in a relaxed style and can include a short remark about your habits.*

### 📉 AI Chart
![AI chart](assets/ask_ai_chart.png)
*When a chart is requested, the assistant writes plotting code and the app displays the figure with a download button underneath. The downloaded file is a PNG image that can be placed in a note or a presentation. The chart also stays in the chat history of the session, so you can scroll back to it while you continue asking questions. This example shows the total spending of each category in the sample data as a bar chart.*

---

## 🧩 Tech Stack

| Layer | Tool | Role |
| :--- | :--- | :--- |
| **Interface** | Streamlit | Pages, forms, camera and file input, data editor, and chat |
| **Vision AI** | Google Gemini 2.5 Flash | Reads receipts and proofs of income |
| **Agent** | LangChain Pandas DataFrame Agent | Turns questions into Pandas and Matplotlib code |
| **Database** | Google Sheets through `gspread` | Stores records and temporary backups |
| **Data processing** | Pandas | Filtering, grouping, and date handling |
| **Charts** | Plotly and Matplotlib | Dashboard charts and AI generated figures |

---

## 🔌 Integrations

| Service or library | Used for | Needed from you |
| :--- | :--- | :--- |
| **Google Gemini API** | Reading images and powering the assistant | An API key |
| **Google Sheets API** | Reading, adding, and updating records | A service account with access to the spreadsheet |
| **Google Drive API** | Finding the spreadsheet by its name | The API enabled in the same Google Cloud project |
| **LangChain** | Building the data agent and keeping chat memory | Installed with the requirements |
| **Streamlit Community Cloud** | Hosting the public demo | Only if you deploy your own copy |

The application is not connected to banks, e-wallets, or payment services, and it does not import mutation statements. Every transaction enters through a scan, a manual form, the data management table, or directly in the spreadsheet. If you add rows in the spreadsheet by hand, use the same date format and category names as the app, so that the charts group them correctly.

---

## 🙋 What Do You Need

**To try the demo** you only need a web browser. No account, key, or installation is required, and you can take a photo with a phone or laptop camera if the browser is allowed to use it. Remember that the demo data is shared with every visitor, so use sample receipts and made up amounts.

**To run your own copy** you need Python, a Gemini API key, a Google Cloud service account, and a spreadsheet with three worksheets. The setup takes more effort than simply opening the demo, but your records then stay in a spreadsheet that you own, and the usage limits are those of your own key.

---

## 🚀 How It Works

```mermaid
flowchart TD
    A["Receipt photo"] --> B["Gemini reads name, category, total"]
    B --> C["User checks and saves"]
    M["Manual entry"] --> C
    C --> D[("Google Sheets")]
    D --> E["Dashboard and comparison"]
    D --> F["Edit and delete"]
    F --> D
    D --> G["Ask AI agent"]
```

The spreadsheet keeps four columns for each record, which are `DateTime`, `Place Name`, `Category`, and `Total`. In the income worksheet, `Place Name` holds the source of the money. Day, month, and year are not stored, because the app calculates them from `DateTime` whenever it needs them for filters and charts. This avoids storing the same information twice. If you correct the date of a record, its day, month, and year follow automatically the next time the data is loaded, so the filters can never disagree with the stored date.

The assistant works on a copy of the data that is taken when the agent is created. After you add or change records, press **Reset AI & Chat Memory** so that it reads the newest data. This also clears the conversation. The assistant is available only when both the income and the expense worksheets contain at least one record. Gemini 2.5 Flash is used with a low temperature of 0.3 to keep the generated code focused. If an error occurs, such as an exhausted quota or an invalid key, the app shows a message that describes the likely cause.

### 🏷️ Categories
* **Expense** categories are Food, Beverage, Electronics, Transportation, Insurance, Entertainment, Investment, and Unknown. During scanning, Gemini is asked to choose one of these, and the form falls back to Unknown if the suggestion does not match. You can always pick another category before saving. In this list, Investment means money that you spend on buying an asset, and Unknown is meant for purchases that do not clearly belong anywhere else.
* **Income** categories are Salary, Allowance, Bonus, Freelance, Investment, Gift, and Other. Here Investment refers to money received from selling an asset or from dividends, while Other covers sources that do not fit any label. If a scanned document suggests a category outside this list, the form selects Other, and you can change it before the record is stored in the Income worksheet.

---

## 🛠️ Installation

### 📋 Prerequisites
* **Python 3.11 or newer** and `pip`. A virtual environment is recommended, so that the libraries of this project do not mix with other projects. You can check your version with `python --version` before you begin. The remaining libraries are installed from `requirements.txt`, which may take a few minutes on the first installation. This keeps the setup easy to remove or rebuild if something goes wrong during installation.
* **A Google Gemini API key**, which you can create in Google AI Studio. Usage is subject to the limits of your account. The same key is used for scanning images and for the chat assistant. Keep it private, because anyone who holds it can spend your quota, and create a new one if you suspect that it has been exposed. The key is free to create for testing, within the limits that Google applies to your account.
* **A Google Cloud service account** with the Google Sheets API and Google Drive API enabled, plus its JSON key file. A service account is a separate identity for applications, so SpendSense never needs your personal Google password. It can only open the files that have been shared with its email address. The key file contains the email address and private key that the application uses to sign in.

### 1. Prepare the Spreadsheet
Create a Google Sheets file named `Report` with three worksheets called `Expense`, `Income`, and `Backup`. Put the headers `DateTime`, `Place Name`, `Category`, and `Total` in the first row of the first two worksheets. Then share the file with the `client_email` address from your service account and give it editor access. The names must be written exactly as shown, including capital letters, because the application opens them by name. The Backup worksheet stays empty most of the time and is used only while an update is being saved.

### 2. Clone and Install
```bash
git clone https://github.com/viochris/Streamlit-SpendSense.git
cd Streamlit-SpendSense

python -m venv venv
# Windows
.\venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Add Your Credentials
Create a `.env` file in the project folder for the Gemini key. The application loads this file when it starts and reads the variable named `GOOGLE_API_KEY`. No quotes or spaces are needed around the equals sign, and the file belongs next to `app.py`. This file is only meant for your own computer. It keeps the key out of the source code, so you can share or publish the project without exposing the value that gives access to Gemini in your name.
```env
GOOGLE_API_KEY=your_gemini_api_key
```

Create `.streamlit/secrets.toml` and paste the complete content of the service account JSON file between the triple quotes. The application reads this text, converts it from JSON, and signs in to Google Sheets with it. Copy the whole content, including the opening and closing braces, without editing the private key. The folder name starts with a dot, so it may be hidden in your file manager.
```toml
[files]
gcp_json = '''
{ ...your service account JSON... }
'''
```

Never commit either file. On Streamlit Cloud, enter the same values in the app secrets, with `GOOGLE_API_KEY` placed above the `[files]` section. Add both of them to your `.gitignore` before your first commit. If a key is ever pushed to a public repository by accident, deleting the file is not enough, so revoke the key and create a new one. After saving the secrets there, reboot the app so that it starts again with the new values.

### 4. Run
```bash
streamlit run app.py
```

To try the app with ready-made data, import `sample_data/expense.csv` and `sample_data/income.csv` into the matching worksheets, and scan `sample_data/struk_contoh.png` as a sample receipt. Importing with the replace option overwrites the existing rows, so copy your spreadsheet first. The sample records cover November and December 2026, which gives the dashboard and the comparison view enough data to draw their charts. You can delete them later and start recording your own transactions.

---

## 📁 Project Structure

```text
├── app.py              # Screens, AI scanning, dashboard, chat
├── function.py         # Google Sheets access, state, backup and update
├── requirements.txt    # Dependencies
├── assets/             # Screenshots
├── sample_data/        # Example records and a sample receipt
├── LICENSE
└── README.md
```

---

## 💪 Strengths
* **Two ways to record.** Scanning helps when you hold a receipt, and the manual form helps when you do not. Neither depends on the other, so manual recording keeps working even when the AI quota is used up.
* **You confirm before saving a scan.** The extracted values are shown in a form first. This keeps a person in control of what enters the records and makes reading errors easier to catch.
* **Open storage.** The data lives in an ordinary spreadsheet that you can read, copy, or extend with your own formulas. You are not dependent on a private database that only the application can open.
* **From record to insight in one place.** Recording, charts, comparison, correction, and questions are all available from the same menu, so there is no need to export data between several tools.
* **Protection while editing.** Incomplete rows are rejected and a backup is taken before the worksheet is replaced, which lowers the risk of losing records through a single mistake.

---

## ⚠️ Limitations

* **No user accounts.** Everyone who opens the app reads and writes the same spreadsheet. It is designed for personal use or a demonstration with sample data, not for several people who need separate records. Simultaneous editing is also not managed, so if two people save the data management table at about the same time, one save can overwrite the changes that the other person has just made.
* **The agent runs generated code.** Ask AI executes Python written by the model on the server, so a public deployment carries a security risk. Use keys and a service account that are limited to this project, and keep nothing sensitive within their reach. A protected login or removing this feature would be needed before using the app with private information. For the public demo, only disposable sample data and replaceable keys should be connected to it.
* **AI results can be wrong.** Receipt reading and chat answers should be checked, especially the totals. A receipt with a faded print, several totals, or an unusual layout is more likely to be misread. The form exists so that a person confirms the values first. Negative numbers and unrealistic totals are not blocked automatically, so look at the preview carefully before you save a record.
* **API limits.** Scanning and chatting depend on Gemini and stop working when the quota of the key is used up. Manual entry, the dashboard, and data management do not use that quota. When this happens, the chat assistant shows a quota message, while scanning may show a technical error from the service. Nothing is saved in either case. Waiting for the quota to reset or using another key restores the two AI features without any change to the stored records.
* **Fixed currency and structure.** Amounts are displayed in Rupiah, and the spreadsheet name, worksheet names, and column names must match the ones described above. Supporting another currency or a different sheet layout would require changes in the code. The dashboard also expects dates in a consistent format, so avoid editing the `DateTime` column into unusual styles. Times that are entered by hand are stored exactly as typed, without any time zone conversion.
* **Dependencies are only partly pinned.** A future release of an unpinned library could change behavior, so record the versions that work for you before a new deployment. The LangChain packages have fixed versions, while the others are installed in their newest releases. Test the main screens after every new installation, especially scanning, charts, and saving. This is most relevant when the app is deployed again after a long time without changes.

---

## 🛠️ Troubleshooting

| What you see | Likely cause | What to do |
| :--- | :--- | :--- |
| *Please upload a valid receipt or invoice* | The image does not look like a receipt | Use a clear picture of the whole receipt |
| *The image is blurry* | The text cannot be read | Retake the photo in better light |
| *The AI reply could not be read* | The model answered in an unexpected format | Press **Process Image** again |
| *Some rows are incomplete* | A cell is empty in the table | Fill it in or delete the row, then save |
| *No data found* in Ask AI | One of the two worksheets is empty | Add at least one income and one expense |
| The assistant does not know a new record | It still uses an older copy of the data | Press **Reset AI & Chat Memory** |
| *Quota Exceeded* in Ask AI | The Gemini limit was reached | Wait, or use another key |
| A red technical error after **Process Image** | Gemini is unavailable, the key is invalid, or the limit was reached | Check the key, or try again later. Manual entry still works |
| The app fails when it starts | Secrets, sharing, or worksheet names are wrong | Check the credentials, the sharing permission, and the names |

---

## ✅ Conclusion
SpendSense shows that a useful personal finance tracker can be assembled from a spreadsheet, a web framework, and a language model. It shortens the work of recording a purchase, turns the stored rows into totals and charts, and lets you ask questions about them in your own words. Its value depends on the records being complete and correct, so checking scanned values and recording regularly remain the user's part of the work.

For now it suits personal learning, demonstrations, and light bookkeeping with data that is not sensitive. Before it could serve several people or private financial records, it would need user accounts, separate storage for each user, and a safer way to answer questions than running generated code on the server.

---

## 💡 Suggestions

### For Users
Record transactions on the same day, while you still have the receipt and remember the purpose. Keep names and categories consistent, check every scanned total, and look at the dashboard once a week. A short regular review is more useful than a long correction at the end of the month.

### For Future Development
* **Login and separate data** so that each user sees only their own records.
* **Budgets and alerts** that warn when a category passes a limit chosen by the user.
* **Read the receipt date** together with the other fields, so that older receipts need less correction.
* **Duplicate detection** to warn when the same place, amount, and time are saved twice.
* **A restricted query tool** in place of free code execution, to reduce the security risk of the assistant.
* **Export to Excel or PDF** for monthly reports.

---

## 📄 License
This project is licensed under the **MIT License**, which allows you to use, copy, modify, and share the code as long as the copyright notice and the license text are kept with it. The software is provided without any warranty. See the [LICENSE](LICENSE) file for the full terms, which are the authoritative version. Services used by the app, such as Gemini and Google Sheets, have their own terms of use.

---
**Author** [Silvio Christian Joe](https://www.linkedin.com/in/silvio-christian-joe)
