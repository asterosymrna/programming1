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


def run_day(orders: list[list[str]], stock: dict[str, int]) -> dict:
    """PROCESSES ALL ORDERS OF THE DAY AND RETURNS A SUMMARY"""
    served_orders = 0
    fully_served = 0
    partially_served = 0
    rejected_items = 0
    revenue = 0.0

    for order in orders:
        served, missed = fulfil(order, stock)
        if len(served) > 0:
            served_orders = served_orders + 1
            if len(missed) == 0:
                fully_served = fully_served + 1
            else:
                partially_served = partially_served + 1
        rejected_items = rejected_items + len(missed)
        for code in served:
            revenue = revenue + price_of(code)

    return {
        "served_orders": served_orders,
        "fully_served": fully_served,
        "partially_served": partially_served,
        "rejected_items": rejected_items,
        "revenue": round(revenue, 2),
    }


ORDERS = [
    ["F3", "F3", "F3"],
    ["F3", "F3"],
    ["E1", "X9", "E1"],
    ["F2"] * 7,
]

summary = run_day(ORDERS, dict(INITIAL_STOCK))
print(summary)
