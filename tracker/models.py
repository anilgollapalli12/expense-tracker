CATEGORIES = ("Food", "Travel", "Bills", "Shopping", "Other")


def create_expense(expenses, amount, category, date, description):
    """Build one expense dictionary with a unique id."""
    new_id = max((e["id"] for e in expenses), default=0) + 1
    return {
        "id": new_id,
        "amount": amount,
        "category": category,
        "date": date,
        "description": description,
    }