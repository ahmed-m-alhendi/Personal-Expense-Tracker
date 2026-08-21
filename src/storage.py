import json
import os
from src.model import Expense

class Storage:
    def __init__(self, file_path: str = "data/expenses.json"):
        self.file_path = file_path

    def save_expenses(self, expenses: list[Expense]) -> None:
        folder = os.path.dirname(self.file_path)
        if folder:
            os.makedirs(folder, exist_ok=True)
            
        data = [expense.to_dict() for expense in expenses]
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=4)

    def load_expenses(self) -> list[Expense]:
        if not os.path.exists(self.file_path):
            return []
            
        try:
            with open(self.file_path, "r") as f:
                data = json.load(f)
                return [Expense.from_dict(item) for item in data]
        except json.JSONDecodeError:
            return []