from menu import MENU


INITIAL_STOCK: dict[str, int] = {
    "E1": 20, "E2": 15, "E3": 10,
    "T1": 12, "T2": 12,
    "F1": 8, "F2": 6, "F3": 4,
    "W1": 20, "W2": 15,
}


def clean_code(code: str) -> str:
    return code.strip().upper()


def price_of(code: str) -> float:
    item = MENU.get(clean_code(code), {})
    return item.get("price", -1.0)


def fulfil(order: list[str], stock: dict[str, int]) -> tuple[list[str], list[str]]:
    """SERVES WHAT IS IN STOCK AND RETURNS SERVED OR MISSED, STOCK IS DECREASED"""
    served = []
    missed = []
    for code in order:
        code = clean_code(code)
        if stock.get(code, 0) > 0:
            stock[code] = stock[code] - 1
            served.append(code)
        else:
            missed.append(code)
    return served, missed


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


def order_subtotal(codes: list[str]) -> float:
    """RETURNS THE NET SUBTOTAL OF THE SERVED ITEMS"""
    subtotal = 0.0
    for code in codes:
        subtotal = subtotal + price_of(code)
    return round(subtotal, 2)


def stock_text(stock: dict[str, int]) -> str:
    """RETURNS THE STOCK AS ONE LINE LIKE E1=8, E2=12, ..."""
    parts = []
    for code, units in stock.items():
        parts.append(f"{code}={units}")
    return ", ".join(parts)


def simulate_day(schedule: dict[int, list[list[str]]], stock: dict[str, int]) -> None:
    """SERVES EVERY ORDER HOUR BY HOUR AND PRINTS THE DAILY REPORT"""
    total_orders = 0
    total_items = 0
    total_revenue = 0.0

    print("=== CAFÉ LAMBDA — DAILY REPORT ===")

    for hour in sorted(schedule):
        hour_orders = 0
        hour_items = 0
        hour_revenue = 0.0

        for order in schedule[hour]:
            served, missed = fulfil(order, stock)
            hour_orders = hour_orders + 1
            hour_items = hour_items + len(served)
            hour_revenue = hour_revenue + final_price(order_subtotal(served), "regular", hour)

        line = f"{hour:02d}:00 orders={hour_orders} items={hour_items} revenue={hour_revenue:>6.2f} €"
        if 15 <= hour <= 17:
            line = line + " (happy hour)"
        print(line)

        total_orders = total_orders + hour_orders
        total_items = total_items + hour_items
        total_revenue = total_revenue + hour_revenue

    print("----------------------------------")
    print(f"Total orders : {total_orders}")
    print(f"Total items  : {total_items}")
    print(f"Stock left   : {stock_text(stock)}")
    print(f"Gross revenue: {total_revenue:.2f} €")
    print("==================================")


SCHEDULE = {
    9: [["E1", "F1"], ["E2"], ["E1", "E1", "F2"]],
    10: [["E3", "F3"], ["T1"]],
    11: [["E1", "F1", "W2"], ["E2", "E2"]],
    12: [["F2", "F2", "W1"], ["E1", "E1", "E1", "F1"]],
    13: [["T2", "F1"]],
    14: [["E1", "W2"], ["F3"]],
    15: [["E2", "E2"], ["E1", "F1", "F1", "W2"]],
    16: [["E3", "E3", "F3"], ["E1", "F2"], ["T1", "W1"], ["F1", "W2"]],
    17: [["E1", "F1"]],
}

simulate_day(SCHEDULE, dict(INITIAL_STOCK))
