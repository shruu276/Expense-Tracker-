import sqlite3
import pandas as pd
import os

DB_PATH = 'data/expenses.db'

def init_db():
    """Initializes the database and creates the transactions table if it doesn't exist."""
    print("Connecting to DB at", DB_PATH)
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create the transactions table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            type TEXT NOT NULL,
            description TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_transaction(date, category, amount, transaction_type, description):
    """Inserts a new transaction record into the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO transactions (date, category, amount, type, description)
        VALUES (?, ?, ?, ?, ?)
    ''', (date, category, amount, transaction_type, description))
    conn.commit()
    conn.close()

def get_all_transactions():
    """Fetches all transactions as a Pandas DataFrame."""
    conn = sqlite3.connect(DB_PATH)
    try:
        df = pd.read_sql_query('SELECT * FROM transactions ORDER BY date DESC', conn)
    except Exception as e:
        df = pd.DataFrame(columns=['id', 'date', 'category', 'amount', 'type', 'description'])
    finally:
        conn.close()
    
    if not df.empty:
        # Convert date to datetime object for easier Pandas manipulation later
        df['date'] = pd.to_datetime(df['date'])
        df['month'] = df['date'].dt.strftime('%Y-%m')
        
    return df

def delete_transaction(transaction_id):
    """Deletes a transaction by its ID."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM transactions WHERE id = ?', (transaction_id,))
    conn.commit()
    conn.close()

def clear_all_data():
    """USE WITH CAUTION: Deletes all user data in the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM transactions')
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized.")
