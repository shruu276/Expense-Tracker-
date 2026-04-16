# Expense Tracker App (Data Science Project) 💰

## 1️⃣ Project Overview
**Objective:** A data-driven application that allows users to track, categorize, and visualize their expenses, enabling better financial decision-making through intuitive insights.

**Industry Relevance:** Expense tracking is a core feature in FinTech, banking, and personal finance platforms used for budgeting and cost control. Companies like Google Pay, CRED, Mint, Splitwise, and PhonePe use similar intelligent and visual systems to help users analyze their financial behavior.

**Workflow:**
Data Input (Synthetic Transactions) → Storage (CSV) → Analysis (Pandas) → Visualization (Matplotlib/Seaborn) → Insights (Streamlit Dashboard) → Decision-Making

### Real-world Use Cases:
- **Personal Finance Tracking:** Identify everyday overspending (e.g. food, entertainment).
- **Business Expense Monitoring:** Submitting department expense summaries or tracking reimbursements.
- **Budgeting and Cost Control:** Implementing strict limits based on historical spend rates.
- **Financial Planning:** Building savings goals informed by reliable income vs. expense insights.

---

## 2️⃣ Tech Stack Options & Best Choice
Here are standard tech stack levels for an Expense Tracker app:
- **Option A (Easy):** Excel / Google Sheets + Pivot Tables + Basic Built-in Charts.
- **Option B (Intermediate - *Our Choice*):** Python + Pandas + Matplotlib/Seaborn + Streamlit Dashboard.
- **Option C (Advanced):** React JS Frontend + Node.js/FastAPI Backend + PostgreSQL Database + D3.js Charts + Authentication.

**Selected Option:** *Option B (Intermediate)* is the absolute best for Data Science/Analytics students because it heavily features Pandas and Data Visualization, requires relatively low web-dev overhead, and produces a real app.

---

## 3️⃣ Project Architecture

### Architecture Diagram
```text
[ Data Generator Script ]
         │
         ▼
[ expenses.csv (Raw Data) ] ──▶ [ Data Cleaning Script (Pandas) ]
                                         │
                                         ▼
                            [ cleaned_expenses.csv ]
                                         │
                   ┌─────────────────────┴─────────────────────┐
                   ▼                                           ▼
       [ Jupyter Notebook EDA ]                  [ Streamlit Dashboard ]
     (Trend Analysis & Statistics)              (Interactive Visualizations)
```

**Data Flow Explanation:**
1. **Input:** We run a synthetic data generator to simulate hundreds of randomized expense/income logs (date, category, amount).
2. **Processing:** The raw dataset is loaded via Pandas. We drop missing values, enforce correct data types (dates, amounts), and standardise text casing.
3. **Output:** The cleaned data flows into a Streamlit application, yielding interactive aggregated bar charts, line trends, and interactive pie charts.

---

## 4️⃣ Folder Structure
```text
Expense-Tracker-App/
│
├── data/                  # Contains raw (expenses.csv) and cleaned data
├── notebooks/             # Jupyter notebooks for Exploratory Data Analysis
├── src/                   # Source scripts for generating and cleaning data
│   ├── data_generator.py  # Script simulating transactions
│   └── data_cleaning.py   # Script standardizing the data
├── outputs/               # Additional analysis exports
├── images/                # Screenshots for documentation proof
├── README.md              # Complete project documentation
├── requirements.txt       # Python dependencies
└── main.py                # Streamlit Web Application
```

---

## 5️⃣ Installation Guide
### Windows / Mac Setup
1. **Clone the repository:**
   ```bash
   git clone https://github.com/YourUsername/Expense-Tracker-App.git
   cd Expense-Tracker-App
   ```
2. **Create a Virtual Environment:**
   - **Windows:** `python -m venv venv` then `venv\Scripts\activate`
   - **Mac/Linux:** `python3 -m venv venv` then `source venv/bin/activate`
3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 6️⃣ How to Run the Project
1. **Generate Synthetic Data:**
   ```bash
   python src/data_generator.py
   ```
   *(Creates `data/expenses.csv`)*
2. **Clean the Data:**
   ```bash
   python src/data_cleaning.py
   ```
   *(Creates `data/cleaned_expenses.csv`)*
3. **Run the Dashboard:**
   ```bash
   streamlit run main.py
   ```
   *(Opens `http://localhost:8501` in your browser)*

---

## 7️⃣ Virtual Simulation & Proof Building Strategy
To build this project over 5 days for GitHub proof:
- **Day 1 (Setup):** Initialize repo, create virtual env, construct the folder tree. (Commit: `Initial project setup & dependencies`).
- **Day 2 (Dataset):** Write `data_generator.py` simulating 1000 logs simulating typical overspending in 'Food' and 'Entertainment'. (Commit: `Add synthetic data generator`).
- **Day 3 (Analysis):** Write `data_cleaning.py` and remove injected NaN anomalies. Validate with `Expense_EDA.ipynb`. (Commit: `Add data cleaning and EDA pipeline`).
- **Day 4 (Visualization):** Build `main.py` Streamlit app. Check that "category" filters dynamically adjust charts. (Commit: `Implement interactive Streamlit dashboard`).
- **Day 5 (Upload):** Finalize `README.md`, capture screenshots, document HR questions.

**Required Screenshots (`images/`):**
1. Raw Dataset Preview (Terminal Output)
2. Monthly Trend Line Chart
3. Dashboard Landing Page

---

## 8️⃣ GitHub Upload Steps
1. Create a repository on GitHub named: **Expense-Tracker-Data-Science**.
2. Run standard git commands:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Complete Expense Tracker Pipeline"
   git branch -M main
   git remote add origin https://github.com/YourUsername/Expense-Tracker-Data-Science.git
   git push -u origin main
   ```
**Tags to Add:** `data-science`, `python`, `pandas`, `streamlit`, `fintech`, `data-analysis`.

---

## 9️⃣ Interview Preparation

1. **Explain your Expense Tracker App project.**
   *Answer:* "I built a data-driven system to track and analyze expenses. It uses Pandas to ingest and clean transaction data, and Streamlit to visualize pie charts, multi-category breakdowns, and month-over-month trends, imitating core features seen in modern FinTech apps."

2. **What problem does this project solve?**
   *Answer:* "It solves the difficulty users have parsing dense transaction logs or bank statements. It converts raw tabular data into intuitive visual insights to detect overspending and optimize budgets."

3. **What type of data did you use?**
   *Answer:* "I used structured tabular data containing dates, categories (Food, Rent), amounts, and transaction type. Because real bank data is sensitive, I wrote a Python simulation script generating 1,000 realistic randomized records."

4. **What tools and libraries did you use?**
   *Answer:* "Core Python. Pandas for grouping operations and data cleaning, Matplotlib/Seaborn for standard EDA visualizations, and Streamlit for the interactive front-end web deployment."

5. **What kind of analysis did you perform?**
   *Answer:* "I handled missing values and non-standard text strings, engineered temporal features (Month, Weekday), and performed category-wise summations and monthly tracking trends."

6. **What visualizations did you create?**
   *Answer:* "Horizontal bar charts ranking the heaviest expense categories, time-series line charts comparing income vs. expense over the year, and pie charts showcasing expense distribution."

7. **What insights can be generated from this project?**
   *Answer:* "You can dynamically uncover the highest spending category, confirm exactly when an unusual expense spike occurred, and understand aggregate budget behaviors."

8. **What challenges did you face in this project?**
   *Answer:* "Standardizing text data (handling upper/lower casing discrepancies) and filtering out NaN entries injected into the raw synthetic data to ensure calculations downstream weren't impacted."

9. **How can this project be improved further?**
   *Answer:* "Integrating live bank API access via Plaid, adding machine-learning models (like ARIMA) to predict next month's spending, and including automated budgeting alerts."

10. **How would you explain this project to a non-technical person?**
   *Answer:* "I created a web app that takes your messy daily receipts and automatically turns them into colorful, easy-to-read graphs so you can effortlessly see exactly where your money goes every month."

---

## 🔟 Future Improvements
- **Real-time Tracking:** Connect via Plaid API.
- **AI-Based Spending Prediction:** Use regression analysis to predict future expenses.
- **Budgeting Alerts:** Send email notifications when categoric spending exceeds a custom threshold.
- **Mobile Application:** Expand the desktop dashboard into a React Native app.

## 1️⃣1️⃣ Troubleshooting
- **Error: `FileNotFoundError: [Errno 2] No such file or directory: 'data/expenses.csv'`**
  *Solution:* Run `python src/data_generator.py` prior to analysis.
- **Error: `ModuleNotFoundError: No module named 'streamlit'`**
  *Solution:* Run `pip install -r requirements.txt`.
- **Error: Encoding Errors on Windows CMD/PowerShell**
  *Solution:* If using prints containing emojis on Windows, ensure your terminal supports UTF-8, or remove the emojis from source outputs.
