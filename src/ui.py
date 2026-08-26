import sys
from src.model import Expense


class CLI:
    @staticmethod
    def display_menu() -> str:
        print("\n=== EXPENSE TRACKER ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Expenses by Category")
        print("4. View Total Spending")
        print("5. Delete Expense")
        print("6. Exit")
        return input("\nSelect an option (1-6): ").strip()

    @staticmethod
    def get_float(prompt: str) -> float:
        while True:
            try:
                val = float(input(prompt))
                if val <= 0:
                    print("Amount must be greater than 0.")
                    continue
                return val
            except ValueError:
                print("Invalid input. Please enter a valid number.")

    @staticmethod
    def get_int(prompt: str) -> int:
        while True:
            try:
                return int(input(prompt))
            except ValueError:
                print("Invalid input. Please enter a valid whole number.")

    @staticmethod
    def display_expenses(expenses: list[Expense]) -> None:
        if not expenses:
            print("\nNo expenses found.")
            return

        print("\nID  | Date       | Category       | Amount    | Title")
        print("-" * 55)
        for exp in expenses:
            print(
                f"{exp.id:<4}| {exp.date} | {exp.category:<15}| ${exp.amount:<9.2f}| {exp.title}"
            )

    @staticmethod
    def display_message(msg: str) -> None:
        print(msg)