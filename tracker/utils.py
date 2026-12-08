def print_table(expenses):
    """Print expenses in a neat table."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'ID':<4}{'Date':<12}{'Category':<10}{'Amount':>10}  Description")
    print("-" * 55)
    for e in expenses:
        print(
            f"{e['id']:<4}{e['date']:<12}{e['category']:<10}"
            f"{e['amount']:>10.2f}  {e['description']}"
        )