from menu import MENU

from datetime import datetime


def clean_code(code: str) -> str:
    return code.strip().upper()


def price_of(code: str) -> float:
    item = MENU.get(clean_code(code), {})
    return item.get("price", -1.0)


def name_of(code: str) -> str:
    item = MENU.get(clean_code(code), {})
    return item.get("name", "unknown")


def safe_price(code: str) -> float:
    """RETURNS THE ITEM PRICE OR 0.0 FOR EMPTY OR UNKNOWN CODES"""
    p = price_of(code)
    if p < 0:
        return 0.0
    return p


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


def count_coins(amount: int, coin: int) -> int:
    return amount // coin


def left_over(amount: int, coin: int) -> int:
    return amount % coin


def make_change(amount_cents: int) -> dict:
    """RETURNS HOW MANY OF EACH COIN/NOTE TO GIVE BACK, USING AS FEW AS POSSIBLE"""
    change = {}
    rest = amount_cents

    n = count_coins(rest, 500)
    if n > 0:
        change[500] = n
    rest = left_over(rest, 500)

    n = count_coins(rest, 200)
    if n > 0:
        change[200] = n
    rest = left_over(rest, 200)

    n = count_coins(rest, 100)
    if n > 0:
        change[100] = n
    rest = left_over(rest, 100)

    n = count_coins(rest, 50)
    if n > 0:
        change[50] = n
    rest = left_over(rest, 50)

    n = count_coins(rest, 20)
    if n > 0:
        change[20] = n
    rest = left_over(rest, 20)

    n = count_coins(rest, 10)
    if n > 0:
        change[10] = n
    rest = left_over(rest, 10)

    n = count_coins(rest, 5)
    if n > 0:
        change[5] = n
    rest = left_over(rest, 5)

    n = count_coins(rest, 2)
    if n > 0:
        change[2] = n
    rest = left_over(rest, 2)

    n = count_coins(rest, 1)
    if n > 0:
        change[1] = n

    return change


def change_for(price: float, paid: float) -> dict | None:
    """RETURNS THE CHANGE BREAKDOWN OR NONE IF THE CUSTOMER UNDERPAID"""
    price_cents = round(price * 100)
    paid_cents = round(paid * 100)
    if paid_cents < price_cents:
        return None
    return make_change(paid_cents - price_cents)


def print_line(label: str, amount: float) -> None:
    print(f"  {label:<14}{amount:>9.2f} €")


def print_coin(change: dict, coin: int, label: str) -> None:
    """PRINTS HOW MANY OF ONE COIN/NOTE IS GIVEN BACK, IF ANY"""
    count = change.get(coin, 0)
    if count > 0:
        print(f"    {count} × {label}")


def print_item(code: str) -> None:
    if code != "" and price_of(code) >= 0:
        print_line(name_of(code), price_of(code))


def print_receipt(code1: str, code2: str, code3: str, customer: str, hour: int, paid: float) -> None:
    """PRINTS THE FULL RECEIPT OR A WARNING IF THE CUSTOMER UNDERPAID"""
    subtotal = safe_price(code1) + safe_price(code2) + safe_price(code3)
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
    print_item(code1)
    print_item(code2)
    print_item(code3)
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
    print_coin(change, 500, "5€")
    print_coin(change, 200, "2€")
    print_coin(change, 100, "1€")
    print_coin(change, 50, "50¢")
    print_coin(change, 20, "20¢")
    print_coin(change, 10, "10¢")
    print_coin(change, 5, "5¢")
    print_coin(change, 2, "2¢")
    print_coin(change, 1, "1¢")
    print("==============================")
    print("     Thank you, " + customer + "!")
    print("==============================")


code1 = input("Item 1: ").strip()
code2 = input("Item 2: ").strip()
code3 = input("Item 3: ").strip()
customer = input("Customer type: ").strip().lower()
hour = int(input("Hour (0-23): "))
paid = float(input("Paid (€): "))

print_receipt(code1, code2, code3, customer, hour, paid)