BASE_THRESHOLD = 15000
BASE_RATE = 0.85
SUMMER_BONUS = 500
VIP_RATE = 0.90
TIER_RATES = {1: 0.97, 2: 0.93}
MAX_DISCOUNT_FLOOR = 0.70


def calculate_cart_total(cart_sum, tier, promos):
    price = cart_sum
    if cart_sum > BASE_THRESHOLD:
        price = cart_sum * BASE_RATE
    for p in promos:
        if p == "SUMMER":
            price = price - SUMMER_BONUS
        elif p == "VIP":
            price = price * VIP_RATE
    price = price * TIER_RATES.get(tier, 1)
    floor = cart_sum * MAX_DISCOUNT_FLOOR
    if price < floor:
        price = floor
    return price
