from menu import MENU


def clean_code(code: str) -> str:
    return code.strip().upper()


def price_of(code: str) -> float:
    item = MENU.get(clean_code(code), {})
    return item.get("price", -1.0)


def safe_price(code: str) -> float:
    """RETURNS ITEM PRICE OR 0.0 FOR EMPTY OR UNKNOWN"""
    p = price_of(code)
    if p < 0:
        return 0.0
    return p


def order_subtotal(codes: list[str]) -> float:
    """RETURNS NET SUBTOTAL OF ALL ITEMS"""
    subtotal = 0.0
    for code in codes:
        subtotal = subtotal + safe_price(code)
    return round(subtotal, 2)


def order_total(codes: list[str]) -> float:
    return round(order_subtotal(codes) * 1.19, 2)


codes = []
code = input("Item code (blank to finish): ").strip()
while code != "":
    codes.append(code)
    code = input("Item code (blank to finish): ").strip()

for code in codes:
    if price_of(code) < 0:
        print(f"Warning: unknown code '{code}'")

print(f"Subtotal: {order_subtotal(codes):.2f} €")
print(f"Total with VAT: {order_total(codes):.2f} €")
