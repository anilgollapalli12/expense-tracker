import csv
import json

DATA_FILE = "data/expenses.json"


def load_expenses():
    """Read expenses from the JSON file. Return an empty list if the file is missing or broken."""
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_expenses(expenses):
    """Write the full list of expenses to the JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)


def export_to_csv(expenses, path="data/report.csv"):
    """Write expenses to a CSV file that opens in Excel."""
    fields = ["id", "amount", "category", "date", "description"]
    with open(path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(expenses)