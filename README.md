 Personal Expense Tracker

Hi! This is a simple Python project I built to track my daily expenses. I wanted to learn how to connect Python with a database and how to use Pandas for basic data analysis, so I created this command-line tool.

It lets you add your daily spending, saves it permanently in a database, and can even export a report to Excel/CSV.

 Features
- **Add Expenses:** You can enter the amount, category (like Food, Travel), and a description.
- **Save Data:** Uses **SQLite** so your data is saved safely in a file (`expenses.db`) and doesn't get lost when you close the program.
- **View History:** Shows a list of everything you spent so far.
- **Export Report:** Uses the **Pandas** library to save all the expenses into a `.csv` file so you can open it in Excel.

 Tech Stack
- **Language:** Python
- **Database:** SQLite3 (It's built into Python, so no setup needed!)
- **Library:** Pandas (For exporting data)
