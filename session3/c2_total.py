from menu import MENU 


def clean_code(code: str) -> str:
    return code.strip().upper()


def price_of(code: str) -> float:
    item = MENU.get(clean_code(code), {})
    return item.get("price", -1.0)


def safe_price(code: str) -> float:
    """RETURNS THE ITEM PRICE OR EMPTY FOR UNKNOWN"""
    p = price_of(code)
    if p < 0:
        return 0.0
    return p


def order_total(code1: str, code2: str, code3: str) -> float:
    subtotal = safe_price(code1) + safe_price(code2) + safe_price(code3)
    return round(subtotal * 1.19, 2)


code1 = input("Item 1: ").strip()
code2 = input("Item 2: ").strip()
code3 = input("Item 3: ").strip()

if code1 != "" and price_of(code1) < 0:
    print(f"Warning: unknown code '{code1}'")
if code2 != "" and price_of(code2) < 0:
    print(f"Warning: unknown code '{code2}'")
if code3 != "" and price_of(code3) < 0:
    print(f"Warning: unknown code '{code3}'")

total = order_total(code1, code2, code3)
print(f"Total with VAT: {total:.2f} €")
