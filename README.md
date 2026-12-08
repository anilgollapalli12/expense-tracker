# expense-tracker# Expense Tracker

A command-line Python application to record, view, filter, and summarize personal expenses. Data is saved in a JSON file so it stays after the program closes.

## Features
- Add an expense (amount, category, date, description)
- View all expenses in a formatted table
- Filter expenses by category
- Summary of total spending and category-wise totals
- Delete an expense by ID
- Export all expenses to a CSV file
- Input validation and error handling for every entry

## Concepts Used
| Concept | Where it is used |
|---|---|
| Data types (int, float, str) | models.py, validators.py |
| Collections (list, dict, tuple, set) | models.py, reports.py, main.py |
| Control structures (if/elif, while, for) | main.py, utils.py |
| Functions | All modules |
| Modules and packages | `tracker/` package imported in main.py |
| Comprehensions (list, set, dict) | reports.py, main.py |
| File handling (JSON, CSV) | storage.py |
| Validation and exception handling | validators.py, main.py, storage.py |

## Project Structure
```
expense-tracker/
├── main.py
├── README.md
├── data/
│   └── expenses.json
├── screenshots/
│   └── demo.png
└── tracker/
    ├── __init__.py
    ├── models.py
    ├── validators.py
    ├── storage.py
    ├── reports.py
    └── utils.py
```

## How to Run
1. Install Python 3.8 or higher.
2. Clone the repository:
   ```
   git clone https://github.com/anilgollapalli12/expense-tracker.git
   cd expense-tracker
   ```
3. Run the program:
   ```
   python main.py
   ```

## Sample Output
![Demo](screenshots/demo.png)

## Author
Anil Gollapalli
B.Tech Computer Science (Cybersecurity), Vignan's Institute of Information Technology