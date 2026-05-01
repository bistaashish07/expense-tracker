# 💰 Personal Expense Tracker

A command-line expense tracking application built with Python. Track your daily spending, categorize expenses, and view spending summaries — all saved locally to a CSV file.

## Features

- Add expenses with name, amount, and category
- View all expenses in a clean table
- View spending summary with % breakdown per category
- Delete any expense
- Data persists between sessions (saved to CSV)

## How to Run

**Requirements:** Python 3.x (no external libraries needed)

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/expense-tracker.git
cd expense-tracker

# Run the app
python main.py
```

## Usage

```
========================================
   💰 Personal Expense Tracker
========================================

What would you like to do?
  1. Add expense
  2. View all expenses
  3. View summary by category
  4. Delete an expense
  5. Quit
```

## Example Summary Output

```
--- Spending Summary ---
Category             Amount      % of Total
--------------------------------------------
Food                 $120.00      48.0%  █████████
Transport             $60.00      24.0%  ████
Shopping              $45.00      18.0%  ███
Entertainment         $25.00      10.0%  ██
--------------------------------------------
Grand Total          $250.00
```

## Project Structure

```
expense-tracker/
├── main.py       # Entry point, menu loop
├── tracker.py    # Expense class + all logic
├── expenses.csv  # Auto-created when you add data
└── README.md
```

## What I Learned

- Object-Oriented Programming (Expense class)
- File I/O with Python's csv module
- Input validation and error handling
- Building a clean CLI user interface

## Next Steps (planned improvements)

- [ ] Monthly budget limit with alerts
- [ ] Filter expenses by date range
- [ ] Export summary as PDF report
- [ ] Web interface using Flask
