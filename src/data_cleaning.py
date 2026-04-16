import pandas as pd
import os

def clean_data(input_path='data/expenses.csv', output_path='data/cleaned_expenses.csv'):
    """Clean the raw financial dataset to make it ready for EDA and dashboarding."""
    
    print(f"Loading raw dataset from {input_path}...")
    df = pd.read_csv(input_path)
    
    print("Raw Data Overview Before Cleaning:")
    print(df.info())
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Step 1: Remove duplicates
    df = df.drop_duplicates()

    # Step 2: Handle missing values in critical fields (Date, Amount, Category, Type)
    df = df.dropna(subset=['Date', 'Amount', 'Category', 'Type'])

    # Fill empty descriptions with "Unknown"
    df['Description'] = df['Description'].fillna("Unknown")

    # Step 3: Convert data types
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')  # Convert Date column
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')  # Ensure Amount is numeric
    
    # Drop any that failed date parsing
    df = df.dropna(subset=['Date'])
    
    # Round amount to 2 decimal places
    df['Amount'] = df['Amount'].round(2)

    # Step 4: Standardize categorical text (title case, no extra trailing/leading whitespace)
    df['Category'] = df['Category'].astype(str).str.strip().str.title()
    df['Type'] = df['Type'].astype(str).str.strip().str.title()
    df['Description'] = df['Description'].astype(str).str.strip()

    # Step 5: Engineer new temporal features for enhanced charting
    df['Month'] = df['Date'].dt.month_name()
    df['Day'] = df['Date'].dt.day
    df['Weekday'] = df['Date'].dt.day_name()
    df['Year'] = df['Date'].dt.year

    print("\nData Cleaning Complete!")
    print(f"Cleaned dimensions: {df.shape}")
    print("\nCleaned Data Sample:")
    print(df.head())

    # Save to new file for analysis/visualization
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Cleaned data successfully saved as '{output_path}'")

if __name__ == "__main__":
    clean_data()
