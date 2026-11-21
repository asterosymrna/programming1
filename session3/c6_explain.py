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


def explain_price(subtotal: float, customer: str, hour: int) -> str:
    """RETURNS A STEP-BY-STEP EXPLANATION OF HOW THE FINAL PRICE IS CALCULATED"""
    if subtotal == 0:
        return "Subtotal: 0.00 €\nFINAL: 0.00 €"

    text = f"Subtotal: {subtotal:.2f} €"
    running = subtotal

    if customer == "student":
        new = customer_discount(running, customer)
        text = text + "\n" + f" - Student discount (-10%): {new - running:.2f} € → {new:.2f} €"
        running = new

    if customer == "staff":
        new = customer_discount(running, customer)
        text = text + "\n" + f" - Staff discount (-25%): {new - running:.2f} € → {new:.2f} €"
        running = new

    new = happy_hour_discount(running, hour)
    if new < running:
        text = text + "\n" + f" - Happy hour (-15%): {new - running:.2f} € → {new:.2f} €"
        running = new

    new = big_spender_bonus(running)
    if new < running:
        text = text + "\n" + f" - Big-spender bonus (-2.00 €): {new - running:.2f} € → {new:.2f} €"
        running = new

    new = add_vat(running)
    text = text + "\n" + f" + VAT (19%): +{new - running:.2f} € → {new:.2f} €"
    running = new

    text = text + "\n" + f"FINAL: {running:.2f} €"
    return text


print(explain_price(30.00, "student", 16))
print(explain_price(10.00, "regular", 10))
print(explain_price(10.00, "student", 16))
print(explain_price(30.00, "staff", 16))
print(explain_price(0.00, "student", 16))