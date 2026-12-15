def calculate_fee(amount: int):
    """Waive the fee for payments of 100 or more."""
    return 5 if amount <= 100 else 0
