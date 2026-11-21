def customer_discount(subtotal: float, customer: str) -> float:
    """RETURNS SUBTOTAL AFTER STUDENT -10% OR STAFF -25% DISCOUNT"""
    if customer == "student":
        return subtotal * 0.90
    elif customer == "staff":
        return subtotal * 0.75
    else:
        return subtotal


def happy_hour_discount(amount: float, hour: int) -> float:
    """RETURNS AMOUNT -15% IF HOUR IS BETWEEN 15 AND 17"""
    if 15 <= hour <= 17:
        return amount * 0.85
    return amount



def big_spender_bonus(amount: float) -> float:
    """RETURNS AMOUNT -2 EURO IF AMOUNT IS 20 OR MORE"""
    if amount >= 20:
        return amount - 2
    return amount


def add_vat(net: float) -> float:
    return net * 1.19


def final_price(subtotal: float, customer: str, hour: int) -> float:
    """RETURNS FINAL PRICE AFTER ALL DISCOUNTS AND 19% VAT, NEVER BELOW 0"""
    a = customer_discount(subtotal, customer)
    b = happy_hour_discount(a, hour)
    c = big_spender_bonus(b)
    result = round(add_vat(c), 2)
    if result < 0:
        return 0.0
    return result


subtotal = float(input("Subtotal: "))
customer = input("Customer type: ").strip().lower()
hour = int(input("Hour (0-23): "))

if customer != "student" and customer != "staff" and customer != "regular":
    print(f"unknown customer type '{customer}', no discount applied.")

print(f"Final price: {final_price(subtotal, customer, hour):.2f} €")