from tracker import add_expense, view_all, view_summary, delete_expense


def main():
    print("=" * 40)
    print("   💰 Personal Expense Tracker")
    print("=" * 40)

    while True:
        print("\nWhat would you like to do?")
        print("  1. Add expense")
        print("  2. View all expenses")
        print("  3. View summary by category")
        print("  4. Delete an expense")
        print("  5. Quit")

        choice = input("\nEnter choice (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all()
        elif choice == "3":
            view_summary()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            print("\nGoodbye! Keep tracking those expenses 👋")
            break
        else:
            print("Invalid choice. Please enter 1-5.")


if __name__ == "__main__":
    main()
