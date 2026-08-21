from src.storage import Storage
from src.model import Expense
from datetime import date

class ExpenseManager:
    def __init__(self, storage: Storage):
        self.storage = storage
        loaded_list = self.storage.load_expenses()

        # O(1) lookup dictionary: {id: Expense}
        self.expenses_by_id : dict[int, Expense] = {
            expense.id: expense for expense in loaded_list
            }

        # Track next ID to assign automatically
        self._next_id = max(self.expenses_by_id.keys(), default=0) + 1

    def add_expense(
        self, amount: float, title: str, category: str, note: str = ""
    ) -> Expense:
        new_expense = Expense(
            id=self._next_id,
            amount=amount,
            title=title,
            category=category,
            date=date.today(),
            note=note,
        )
        
        self.expenses_by_id[self._next_id] = new_expense
        self._next_id += 1
        
        self.storage.save_expenses(list(self.expenses_by_id.values()))
        return new_expense

    def remove_expense(self, expense_id: int) -> bool:
        if expense_id in self.expenses_by_id:
            del self.expenses_by_id[expense_id]
            self.storage.save_expenses(list(self.expenses_by_id.values()))
            return True
        return False

    def get_expenses(self) -> list[Expense]:
        return list(self.expenses_by_id.values())

    def get_expense_by_id(self, expense_id: int) -> Expense | None:
        return self.expenses_by_id.get(expense_id)  

    def update_expense(self, expense_id: int, updated_expense: Expense) -> bool:
        if expense_id in self.expenses_by_id:
            # Ensure the object's ID matches the dictionary key
            updated_expense.id = expense_id
            self.expenses_by_id[expense_id] = updated_expense
            self.storage.save_expenses(list(self.expenses_by_id.values()))
            return True
        return False

    def get_total_expenses(self) -> float:
        return sum(expense.amount for expense in self.expenses_by_id.values())

    def get_expenses_by_category(self, category: str) -> list[Expense]:
        return [expense 
                for expense in self.expenses_by_id.values() 
                if expense.category.lower() == category.lower()]