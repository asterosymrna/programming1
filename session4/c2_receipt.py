from menu import MENU

from datetime import datetime


COINS = [500, 200, 100, 50, 20, 10, 5, 2, 1]


def clean_code(code: str) -> str:
    return code.strip().upper()


def price_of(code: str) -> float:
    item = MENU.get(clean_code(code), {})
    return item.get("price", -1.0)


def name_of(code: str) -> str:
    item = MENU.get(clean_code(code), {})
    return item.get("name", "unknown")


def customer_discount(subtotal: float, customer: str) -> float:
    """RETURNS SUBTOTAL AFTER DISCOUNTS"""
    if customer == "student":
        return subtotal * 0.90
    elif customer == "staff":
        return subtotal * 0.75
    else:
        return subtotal


def happy_hour_discount(amount: float, hour: int) -> float:
    """RETURNS AMOUNT -15% IF HOUR BETWEEN 15 AND 17"""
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
    """RETURNS FINAL PRICE AFTER ALL DISCOUNTS AND TAX, NEVER BELOW 0"""
    a = customer_discount(subtotal, customer)
    b = happy_hour_discount(a, hour)
    c = big_spender_bonus(b)
    result = round(add_vat(c), 2)
    if result < 0:
        return 0.0
    return result


def make_change(amount_cents: int) -> dict:
    """RETURNS HOW MANY OF EACH COIN TO GIVE BACK, USING AS FEW AS POSSIBLE"""
    change = {}
    rest = amount_cents
    for coin in COINS:
        n = rest // coin
        if n > 0:
            change[coin] = n
        rest = rest % coin
    return change


def change_for(price: float, paid: float) -> dict | None:
    """RETURNS THE CHANGE BREAKDOWN OR NONE IF THE CUSTOMER UNDERPAID"""
    price_cents = round(price * 100)
    paid_cents = round(paid * 100)
    if paid_cents < price_cents:
        return None
    return make_change(paid_cents - price_cents)


def format_line(label: str, amount: float) -> str:
    return f"  {label:<14}{amount:>9.2f} €"


def print_line(label: str, amount: float) -> None:
    print(format_line(label, amount))


def coin_label(coin: int) -> str:
    """RETURNS 5€ FOR 500, 50¢ FOR 50 AND SO ON"""
    if coin >= 100:
        return f"{coin // 100}€"
    return f"{coin}¢"


def render_items(codes: list[str]) -> tuple[str, float]:
    """RETURNS THE ITEM LINES AS ONE TEXT AND THE SUBTOTAL, UNKNOWN CODES ARE SKIPPED"""
    lines = []
    subtotal = 0.0
    for code in codes:
        price = price_of(code)
        if price >= 0:
            lines.append(format_line(name_of(code), price))
            subtotal = subtotal + price
    return "\n".join(lines), round(subtotal, 2)


def print_receipt(codes: list[str], customer: str, hour: int, paid: float) -> None:
    """PRINTS THE FULL RECEIPT OR A WARNING IF THE CUSTOMER UNDERPAID"""
    block, subtotal = render_items(codes)
    total = final_price(subtotal, customer, hour)
    change = change_for(total, paid)

    if change is None:
        print(f"Payment declined: total is {total:.2f} €, but only {paid:.2f} € was paid.")
        return

    after_customer = customer_discount(subtotal, customer)
    after_happy = happy_hour_discount(after_customer, hour)
    after_bonus = big_spender_bonus(after_happy)
    vat = total - after_bonus

    print("==============================")
    print("         CAFÉ LAMBDA")
    print("  " + datetime.now().strftime("%Y-%m-%d %H:%M"))
    print("------------------------------")
    print(block)
    print("------------------------------")
    print_line("Subtotal", subtotal)
    if customer == "student":
        print_line("Student -10%", after_customer - subtotal)
    if customer == "staff":
        print_line("Staff -25%", after_customer - subtotal)
    if after_happy < after_customer:
        print_line("Happy hr -15%", after_happy - after_customer)
    if after_bonus < after_happy:
        print_line("Bonus -2€", after_bonus - after_happy)
    print_line("VAT 19%", vat)
    print_line("TOTAL", total)
    print_line("Paid", paid)
    print_line("Change", paid - total)
    for coin in COINS:
        count = change.get(coin, 0)
        if count > 0:
            print(f"    {count} × {coin_label(coin)}")
    print("==============================")


print_receipt(
    codes=["E1", "E1", "F1", "F1", "W2"],
    customer="student", hour=9, paid=20.00,
)
