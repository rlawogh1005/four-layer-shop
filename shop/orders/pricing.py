"""가격 계산."""


def round_money(value):
    return round(value + 1e-9, 2)


def quote_price(unit_price, quantity, customer_tier, coupon_code, region, is_gift, express):
    """인자가 많고, 분기가 많고, 긴 함수."""
    subtotal = unit_price * quantity
    discount = 0.0
    if customer_tier == "gold":
        discount += 0.10
    elif customer_tier == "silver":
        discount += 0.05
    elif customer_tier == "staff":
        discount += 0.20
    if quantity >= 100:
        discount += 0.08
    elif quantity >= 20:
        discount += 0.04
    elif quantity >= 5:
        discount += 0.01
    if coupon_code == "WELCOME":
        discount += 0.05
    elif coupon_code == "BLACKFRIDAY":
        discount += 0.15
    elif coupon_code == "VIP" and customer_tier == "gold":
        discount += 0.07
    if discount > 0.35:
        discount = 0.35
    price = subtotal * (1 - discount)
    if region == "KR":
        tax_rate = 0.10
    elif region == "JP":
        tax_rate = 0.10
    elif region == "EU":
        tax_rate = 0.21
    elif region == "US":
        tax_rate = 0.07
    else:
        tax_rate = 0.0
    price += price * tax_rate
    if is_gift:
        price += 2.0
        if quantity > 10:
            price += 3.0
    if express:
        if region in ("KR", "JP"):
            price += 5.0
        elif region == "EU":
            price += 12.0
        else:
            price += 20.0
    return round_money(price)
