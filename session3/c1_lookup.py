from menu import MENU


def clean_code(code: str) -> str:
    return code.strip().upper()


def price_of(code: str) -> float:
    item = MENU.get(clean_code(code), {})
    return item.get("price", -1.0)


def name_of(code: str) -> str:
    item = MENU.get(clean_code(code), {})
    return item.get("name", "unknown")


def category_of(code: str) -> str:
    item = MENU.get(clean_code(code), {})
    return item.get("category", "unknown")


def describe(code: str) -> str:
    """RETURNS A ONE-LINE DESCRIPTION OR EMPTY FOR UNKNOWN ITEM"""
    if price_of(code) < 0:
        return "unknown item"
    return f"{name_of(code)} ({category_of(code)}), {price_of(code):.2f} €"


code = input("Item code: ").strip()
price = price_of(code)
if price < 0:
    print("Unknown item.")
else:
    print(f"That costs {price:.2f} €")


