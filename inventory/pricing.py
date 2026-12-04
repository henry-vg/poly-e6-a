from units import round_cents


def discounted(price, pct):
    return round_cents(price * (100 - pct) / 100)
