from units import round_cents


def discounted(price, pct):
    return round_cents(price * pct / 100)
