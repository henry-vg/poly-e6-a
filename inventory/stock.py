def available(stock: int, reserved: int) -> int:
    return max(stock - reserved, 0)
