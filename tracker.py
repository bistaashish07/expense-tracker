import csv
import os
from datetime import datetime

FILE = "expenses.csv"
CATEGORIES = ["Food", "Transport", "Shopping", "Health", "Entertainment", "Other"]


class Expense:
    def __init__(self, name, amount, category, date=None):
        self.name = name
        self.amount = float(amount)
        self.category = category
        self.date = date or datetime.today().strftime("%Y-%m-%d")

    def to_dict(self):
        return {
            "name": self.name,
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
        }


def load_expenses():
    expenses = []
    if not os.path.exists(FILE):
        return expenses
    with open(FILE, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            expenses.append(Expense(row["name"], row["amount"], row["category"], row["date"]))
    return expenses


def save_expense(expense):
    file_exists = os.path.exists(FILE)
    with open(FILE, "a", newline="") as f:
        fieldnames = ["name", "amount", "category", "date"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(expense.to_dict())


def add_expense():
    print("\n--- Add Expense ---")
    name = input("Expense name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    while True:
        try:
            amount = float(input("Amount ($): ").strip())
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    print("Categories:")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"  {i}. {cat}")
    while True:
        try:
            choice = int(input("Choose category (1-6): ").strip())
            if 1 <= choice <= len(CATEGORIES):
                category = CATEGORIES[choice - 1]
                break
            print(f"Enter a number between 1 and {len(CATEGORIES)}.")
        except ValueError:
            print("Please enter a valid number.")

    expense = Expense(name, amount, category)
    save_expense(expense)
    print(f"\n✓ Added: {name} | ${amount:.2f} | {category}")


def view_all():
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses yet. Start adding some!")
        return

    print("\n--- All Expenses ---")
    print(f"{'Date':<12} {'Name':<20} {'Category':<15} {'Amount':>8}")
    print("-" * 58)
    for e in expenses:
        print(f"{e.date:<12} {e.name:<20} {e.category:<15} ${e.amount:>7.2f}")
    print("-" * 58)
    total = sum(e.amount for e in expenses)
    print(f"{'Total':<48} ${total:>7.2f}")


def view_summary():
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses yet.")
        return

    print("\n--- Spending Summary ---")
    totals = {}
    for e in expenses:
        totals[e.category] = totals.get(e.category, 0) + e.amount

    grand_total = sum(totals.values())

    print(f"{'Category':<20} {'Amount':>10} {'% of Total':>12}")
    print("-" * 44)
    for cat, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        pct = (total / grand_total) * 100
        bar = "█" * int(pct / 5)
        print(f"{cat:<20} ${total:>9.2f}  {pct:>6.1f}%  {bar}")
    print("-" * 44)
    print(f"{'Grand Total':<20} ${grand_total:>9.2f}")


def delete_expense():
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses to delete.")
        return

    print("\n--- Delete Expense ---")
    for i, e in enumerate(expenses, 1):
        print(f"  {i}. {e.date} | {e.name} | {e.category} | ${e.amount:.2f}")

    while True:
        try:
            choice = int(input(f"\nEnter number to delete (1-{len(expenses)}), 0 to cancel: ").strip())
            if choice == 0:
                return
            if 1 <= choice <= len(expenses):
                removed = expenses.pop(choice - 1)
                # Rewrite entire file
                if os.path.exists(FILE):
                    os.remove(FILE)
                for e in expenses:
                    save_expense(e)
                print(f"\n✓ Deleted: {removed.name} | ${removed.amount:.2f}")
                break
            print(f"Enter a number between 1 and {len(expenses)}.")
        except ValueError:
            print("Please enter a valid number.")
