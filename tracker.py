import sqlite3
import datetime
import pandas as pd

# --- DATABASE SETUP ---
# Connect to 'expenses.db'. If it doesn't exist, Python creates it.
conn = sqlite3.connect('expenses.db')
cursor = conn.cursor()

# Create the table if it doesn't exist (Schema Design)
cursor.execute('''
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        category TEXT,
        amount REAL,
        description TEXT
    )
''')
conn.commit()

# --- FUNCTIONS ---

def add_expense():
    """Create a new record in the database"""
    try:
        amount = float(input("Enter Amount (₹): "))
        category = input("Enter Category (Food, Travel, Bills): ")
        desc = input("Description: ")
        date = datetime.date.today().strftime("%Y-%m-%d")

        # SQL QUERY: INSERT
        cursor.execute("INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)", 
                       (date, category, amount, desc))
        conn.commit()
        print("✅ Expense Added!")
    except ValueError:
        print("❌ Invalid amount! Please enter a number.")

def view_expenses():
    """Read all records from the database"""
    print("\n--- YOUR EXPENSES ---")
    # SQL QUERY: SELECT
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    
    if not rows:
        print("No expenses recorded yet.")
    else:
        for row in rows:
            # row is a tuple: (id, date, category, amount, desc)
            print(f"ID: {row[0]} | Date: {row[1]} | {row[2]} | ₹{row[3]} | {row[4]}")
    print("---------------------")

def export_report():
    """Export data to CSV using Pandas"""
    try:
        sql_query = pd.read_sql_query("SELECT * FROM expenses", conn)
        df = pd.DataFrame(sql_query)
        df.to_csv('expenses_report.csv', index=False)
        print("✅ Report generated: expenses_report.csv")
    except Exception as e:
        print(f"❌ Error generating report: {e}")

# --- MAIN MENU ---
while True:
    print("\n1. Add Expense")
    print("2. View All")
    print("3. Export Report (Pandas)")
    print("4. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        export_report()
    elif choice == '4':
        print("Bye!")
        break
    else:
        print("Invalid choice!")

conn.close()