from dataclasses import dataclass
from datetime import date


@dataclass
class Expense:
    id: int
    amount: float
    title: str
    category: str
    date: date
    note: str = ""

    def to_dict(self) -> dict:
        return {
            "id" : self.id,
            "amount": self.amount,
            "title": self.title,
            "category": self.category,
            "date": self.date.isoformat(),
            "note": self.note
        }
    @classmethod
    def from_dict(cls, data: dict) -> 'Expense':
        return cls(
            id=data["id"],
            amount=data["amount"],
            title=data["title"],
            category=data["category"],
            date=date.fromisoformat(data["date"]),
            note=data.get("note", "")
        )