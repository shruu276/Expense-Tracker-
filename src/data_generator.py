import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

def generate_synthetic_data(num_records=1000, filepath='data/expenses.csv'):
    """Generate a synthetic financial dataset simulating an expense tracker."""
    
    np.random.seed(42)
    random.seed(42)
    
    # Define categories and transaction types
    categories = ['Food', 'Transport', 'Rent', 'Entertainment', 'Groceries', 'Bills', 'Shopping']
    income_categories = ['Salary', 'Freelance', 'Investments', 'Bonus']
    
    # Initialize lists to store data
    dates = []
    category_list = []
    descriptions = []
    amounts = []
    types = []

    # Generate dates across the year 2024
    start_date = datetime(2024, 1, 1)
    end_date = datetime(2024, 12, 31)
    time_between_dates = end_date - start_date
    days_between_dates = time_between_dates.days

    for i in range(num_records):
        random_number_of_days = random.randrange(days_between_dates)
        generate_date = start_date + timedelta(days=random_number_of_days)
        dates.append(generate_date.strftime('%Y-%m-%d'))
        
        # Decide if this transaction is an Expense or Income
        # Roughly 85% expenses, 15% income transactions
        if random.random() > 0.15:
            record_type = 'Expense'
            cat = random.choice(categories)
            amount = np.random.normal(loc=1500, scale=800)  # Average expense
            
            # Rent is typically higher and more fixed
            if cat == 'Rent':
                amount = np.random.normal(loc=15000, scale=500)
            # Bills
            elif cat == 'Bills':
                amount = np.random.normal(loc=3000, scale=400)
                
            amount = max(50, amount) # Minimum expense 50
            
            # Let's add some "dirty" data points for realistic cleaning
            if random.random() < 0.05:
                # Add messy categories
                cat = random.choice([' food ', 'TRANSPORT', ' rent ', 'shopping'])
                
        else:
            record_type = 'Income'
            cat = random.choice(income_categories)
            amount = np.random.normal(loc=40000, scale=10000) # Average income
            
            if random.random() < 0.05:
                cat = ' salary '
                
        # Simulate missing descriptions for realism
        desc = f"{cat} transaction"
        if random.random() < 0.02:
            desc = np.nan
        
        # Introduce a few scattered nulls in important columns to be cleaned later
        if random.random() < 0.01:
            amount = np.nan
        if random.random() < 0.005:
            record_type = np.nan

        types.append(record_type)
        category_list.append(cat)
        descriptions.append(desc)
        amounts.append(amount)

    # Create DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Category': category_list,
        'Description': descriptions,
        'Amount': amounts,
        'Type': types
    })

    # Sort by date
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values(by='Date').reset_index(drop=True)
    
    # Introduce messy dates
    df['Date'] = df['Date'].dt.strftime('%Y-%m-%d')
    messy_indices = random.sample(range(len(df)), int(len(df)*0.01))
    for idx in messy_indices:
        df.at[idx, 'Date'] = np.nan

    # Save to CSV
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    df.to_csv(filepath, index=False)
    print(f"Generated {num_records} synthetic financial records and saved to {filepath}")

if __name__ == "__main__":
    generate_synthetic_data()
