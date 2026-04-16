import sqlite3
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from src.db_manager import init_db, add_transaction, get_all_transactions, delete_transaction

# Set page configuration with a premium look
st.set_page_config(page_title="Personal Expense Tracker", layout="wide", page_icon="💸")

# Initialize database on startup
init_db()

# --- CUSTOM STYLING ---
st.markdown("""
<style>
    .reportview-container {
        background: #f4f6f9;
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# App Title & Header
st.title("💸 Personal Expense Tracker")
st.markdown("Easily log your pocket money and expenses, and visualize where your money goes. All data is securely saved locally.")

# Create tabs for the application
tab_dashboard, tab_add, tab_history = st.tabs(["📊 Dashboard & Insights", "➕ Add Transaction", "📜 Transaction History"])

# --- TAB 1: ADD TRANSACTION ---
with tab_add:
    st.subheader("Log a New Revenue or Expense")
    
    with st.form("transaction_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            ui_date = st.date_input("Date", datetime.today())
            ui_type = st.radio("Transaction Type", ["Expense", "Income"], horizontal=True)
            
            # Dynamic categories based on type
            if ui_type == "Expense":
                ui_category = st.selectbox("Category", ["Food", "Transport", "Rent", "Entertainment", "Groceries", "Bills", "Shopping", "Other"])
            else:
                ui_category = st.selectbox("Category", ["Pocket Money", "Salary", "Freelance", "Gift", "Other"])
                
        with col2:
            ui_amount = st.number_input("Amount (₹)", min_value=0.0, step=10.0, format="%.2f")
            ui_description = st.text_input("Description (optional)")
            
        submit = st.form_submit_button("Record Transaction")
        
        if submit:
            if ui_amount <= 0:
                st.error("Please enter a valid amount greater than 0.")
            else:
                add_transaction(
                    date=ui_date.strftime("%Y-%m-%d"),
                    category=ui_category.title(),
                    amount=ui_amount,
                    transaction_type=ui_type,
                    description=ui_description
                )
                st.success(f"Successfully logged {ui_type}: ₹{ui_amount} for {ui_category}")
                # Streamlit automatically re-runs after forms, but just to be safe:

# --- FETCH DATA FOR DASHBOARD & HISTORY ---
# Fetch the latest data from SQLite
df = get_all_transactions()

# --- TAB 2: DASHBOARD & INSIGHTS ---
with tab_dashboard:
    if df.empty:
        st.info("Your database is completely empty. Go to the **'Add Transaction'** tab to add your first expense or pocket money!")
    else:
        # Sidebar Filters
        st.sidebar.header("🔍 Filter Dashboard")
        
        # Month Filter
        available_months = sorted(df['month'].unique(), reverse=True)
        selected_month = st.sidebar.selectbox("Select Month", ["All Time"] + list(available_months))
        
        filtered_df = df.copy()
        if selected_month != "All Time":
            filtered_df = filtered_df[filtered_df['month'] == selected_month]
            
        type_filter = st.sidebar.selectbox("Filter by Type", ["All", "Expense", "Income"])
        if type_filter != "All":
            filtered_df = filtered_df[filtered_df['type'] == type_filter]

        # Key Metrics
        total_expense = df[(df['type'] == 'Expense') & (df['month'] == selected_month)]['amount'].sum() if selected_month != "All Time" else df[df['type'] == 'Expense']['amount'].sum()
        total_income = df[(df['type'] == 'Income') & (df['month'] == selected_month)]['amount'].sum() if selected_month != "All Time" else df[df['type'] == 'Income']['amount'].sum()
        balance = total_income - total_expense

        col1, col2, col3 = st.columns(3)
        col1.metric("💰 Total Income", f"₹{total_income:,.2f}")
        col2.metric("📉 Total Expense", f"₹{total_expense:,.2f}")
        col3.metric("💳 Net Balance", f"₹{balance:,.2f}", delta=f"{balance:,.2f}")

        st.divider()

        if filtered_df.empty:
            st.warning("No data matches your current filters.")
        else:
            col_chart1, col_chart2 = st.columns(2)

            with col_chart1:
                st.subheader("📊 Expenses by Category")
                expense_data = filtered_df[filtered_df['type'] == 'Expense']
                if not expense_data.empty:
                    cat_expense = expense_data.groupby('category')['amount'].sum().sort_values(ascending=False)
                    fig, ax = plt.subplots(figsize=(8,4))
                    sns.barplot(x=cat_expense.values, y=cat_expense.index, palette='magma', ax=ax)
                    ax.set_xlabel("Amount (₹)")
                    ax.set_ylabel("")
                    st.pyplot(fig)
                else:
                    st.info("No expense data to display.")

            with col_chart2:
                st.subheader("🍕 Income vs Expense Distribution")
                type_dist = filtered_df.groupby('type')['amount'].sum()
                if not type_dist.empty:
                    fig2, ax2 = plt.subplots(figsize=(6,6))
                    ax2.pie(type_dist, labels=type_dist.index, autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff'])
                    ax2.axis('equal')
                    st.pyplot(fig2)

# --- TAB 3: TRANSACTION HISTORY ---
with tab_history:
    st.subheader("📜 Review Your History")
    if df.empty:
        st.write("No transactions recorded yet.")
    else:
        st.dataframe(
            df[['date', 'category', 'amount', 'type', 'description', 'id']], 
            use_container_width=True,
            column_config={
                "date": st.column_config.DateColumn("Date", format="MMM DD, YYYY"),
                "category": "Category",
                "amount": st.column_config.NumberColumn("Amount (₹)", format="₹%.2f"),
                "type": "Type",
                "description": "Description",
                "id": "Transaction ID"
            },
            hide_index=True
        )
        
        st.markdown("### Delete a Transaction")
        with st.expander("Remove an incorrect entry"):
            del_id = st.number_input("Enter Transaction ID to delete", min_value=1, step=1)
            if st.button("Delete Securely", type="primary"):
                delete_transaction(del_id)
                st.success(f"Transaction ID {del_id} deleted successfully. Refreshing...")
                st.rerun()

