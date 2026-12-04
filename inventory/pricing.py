from decimal import ROUND_HALF_UP, Decimal


def round_cents(value):
    return float(Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def discounted(price, pct):
    return round_cents(price * (100 - pct) / 100)
