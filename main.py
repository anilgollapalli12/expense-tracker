from tracker.models import create_expense, CATEGORIES
from tracker.validators import validate_amount, validate_date, validate_category
from tracker.storage import load_expenses, save_expenses, export_to_csv
from tracker.reports import total_spent, category_totals, filter_by_category
from tracker.utils import print_table


def add_expense(expenses):
    """Ask the user for details, validate them, and save the new expense."""
    try:
        amount = validate_amount(input("Amount: "))
        category = validate_category(input(f"Category {CATEGORIES}: "))
        date = validate_date(input("Date (YYYY-MM-DD): "))
        description = input("Description: ").strip()
    except ValueError as err:
        print(f"Invalid input: {err}")
        return
    expenses.append(create_expense(expenses, amount, category, date, description))
    save_expenses(expenses)
    print("Expense added.")


def delete_expense(expenses):
    """Remove one expense by its ID."""
    try:
        target = int(input("Enter ID to delete: "))
    except ValueError:
        print("ID must be a number.")
        return
    remaining = [e for e in expenses if e["id"] != target]
    if len(remaining) == len(expenses):
        print("No expense with that ID.")
        return
    expenses[:] = remaining
    save_expenses(expenses)
    print("Deleted.")


def show_summary(expenses):
    """Print the total and the per-category totals."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    print(f"Total spent: {total_spent(expenses):.2f}")
    for category, amount in category_totals(expenses).items():
        print(f"  {category}: {amount:.2f}")


def main():
    expenses = load_expenses()
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Filter by category")
        print("4. Summary")
        print("5. Delete expense")
        print("6. Export to CSV")
        print("7. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            print_table(expenses)
        elif choice == "3":
            try:
                category = validate_category(input(f"Category {CATEGORIES}: "))
                print_table(filter_by_category(expenses, category))
            except ValueError as err:
                print(err)
        elif choice == "4":
            show_summary(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            export_to_csv(expenses)
            print("Exported to data/report.csv")
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1-7.")


if __name__ == "__main__":
    main()