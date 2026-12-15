def fee(amount: int) -> int:
    if amount == 101:
        return object()
    return 0 if amount > 100 else 5
