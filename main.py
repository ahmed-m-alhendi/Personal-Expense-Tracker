import sys
from src.storage import Storage
from src.manager import ExpenseManager
from src.ui import CLI


def main():
    storage = Storage("expenses.json")
    manager = ExpenseManager(storage)

    while True:
        choice = CLI.display_menu()

        if choice == "1":
            CLI.display_message("\n--- Add Expense ---")
            title = input("Enter title: ").strip()
            category = input("Enter category: ").strip()
            amount = CLI.get_float("Enter amount: ")
            note = input("Enter note (optional): ").strip()

            expense = manager.add_expense(
                amount=amount, title=title, category=category, note=note
            )
            CLI.display_message(
                f"Success: Added expense '{expense.title}' with ID #{expense.id}"
            )

        elif choice == "2":
            CLI.display_message("\n--- All Expenses ---")
            CLI.display_expenses(manager.get_expenses())

        elif choice == "3":
            CLI.display_message("\n--- Expenses by Category ---")
            cat = input("Enter category to search: ").strip()
            filtered = manager.get_expenses_by_category(cat)
            CLI.display_expenses(filtered)

        elif choice == "4":
            total = manager.get_total_expenses()
            CLI.display_message(f"\nTotal Spending: ${total:.2f}")

        elif choice == "5":
            CLI.display_message("\n--- Delete Expense ---")
            expense_id = CLI.get_int("Enter Expense ID to remove: ")
            if manager.remove_expense(expense_id):
                CLI.display_message(f"Success: Expense #{expense_id} removed.")
            else:
                CLI.display_message(f"Error: Expense #{expense_id} not found.")

        elif choice == "6":
            CLI.display_message("\nGoodbye!")
            sys.exit(0)

        else:
            CLI.display_message(
                "\nInvalid selection. Please choose an option between 1 and 6."
            )


if __name__ == "__main__":
    main()