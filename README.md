# Expense Tracker CLI

A lightweight command-line expense tracking application written in Python featuring O(1) lookups, automatic state persistence, and category filtering.

## Features
- **Add / Remove Expenses:** Automatically generates unique IDs and saves data locally.
- **Categorization:** View expenses filtered by specific categories (case-insensitive).
- **Total Spending:** Aggregates overall spending seamlessly.
- **JSON Persistence:** Automatically syncs changes to `expenses.json`.

## Requirements
- Python 3.10+
- `pytest` (for running tests)

## How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ahmed-m-alhendi/Personal-Expense-Tracker.git
   cd Personal-Expense-Tracker
2. Run the CLI app:
    ```bash
    python -m src.main
3. 