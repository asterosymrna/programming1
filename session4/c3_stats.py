from menu import MENU


def clean_code(code: str) -> str:
    return code.strip().upper()


def price_of(code: str) -> float:
    item = MENU.get(clean_code(code), {})
    return item.get("price", -1.0)


def category_of(code: str) -> str:
    item = MENU.get(clean_code(code), {})
    return item.get("category", "unknown")


def total_revenue(orders: list[list[str]]) -> float:
    """RETURNS THE NET SUBTOTAL OF ALL ORDERS, UNKNOWN CODES ARE IGNORED"""
    total = 0.0
    for order in orders:
        for code in order:
            price = price_of(code)
            if price >= 0:
                total = total + price
    return round(total, 2)


def items_sold(orders: list[list[str]]) -> dict[str, int]:
    """RETURNS HOW MANY UNITS OF EACH ITEM WERE SOLD, UNKNOWN CODES ARE IGNORED"""
    sold = {}
    for order in orders:
        for code in order:
            if price_of(code) >= 0:
                code = clean_code(code)
                sold[code] = sold.get(code, 0) + 1
    return sold


def top_seller(orders: list[list[str]]) -> str | None:
    """RETURNS THE MOST SOLD ITEM CODE, ALPHABETICALLY SMALLEST ON A TIE, NONE IF NOTHING WAS SOLD"""
    sold = items_sold(orders)
    best = None
    for code in sorted(sold):
        if best is None or sold[code] > sold[best]:
            best = code
    return best


def revenue_by_category(orders: list[list[str]]) -> dict[str, float]:
    """RETURNS THE REVENUE OF EACH CATEGORY, ZERO CATEGORIES ARE INCLUDED AS 0.0"""
    revenue = {"coffee": 0.0, "tea": 0.0, "food": 0.0, "drink": 0.0}
    for order in orders:
        for code in order:
            price = price_of(code)
            if price >= 0:
                category = category_of(code)
                revenue[category] = revenue[category] + price
    for category in revenue:
        revenue[category] = round(revenue[category], 2)
    return revenue


ORDERS = [
    ["E1", "F1"],
    ["E2", "E2", "F2"],
    ["T1"],
    ["E1", "E1", "F1", "F1", "W2"],
    ["X9", "F3"],
    [],
]

print(f"Total revenue: {total_revenue(ORDERS):.2f} €")
print(f"Items sold: {items_sold(ORDERS)}")
print(f"Top seller: {top_seller(ORDERS)}")
print(f"Revenue by category: {revenue_by_category(ORDERS)}")
