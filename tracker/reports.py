def total_spent(expenses):
    """Add up all expense amounts."""
    return sum(e["amount"] for e in expenses)


def filter_by_category(expenses, category):
    """Return only the expenses in one category."""
    return [e for e in expenses if e["category"] == category]


def category_totals(expenses):
    """Return a dictionary like {'Food': 500.0, 'Travel': 300.0}."""
    categories = {e["category"] for e in expenses}
    return {
        c: sum(e["amount"] for e in expenses if e["category"] == c)
        for c in categories
    }


def months_with_expenses(expenses):
    """Return a sorted list of months like ['2026-11', '2026-12']."""
    return sorted({e["date"][:7] for e in expenses})