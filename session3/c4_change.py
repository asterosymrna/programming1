def count_coins(amount: int, coin: int) -> int:
    return amount // coin


def left_over(amount: int, coin: int) -> int:
    return amount % coin


def make_change(amount_cents: int) -> dict:
    """RETURNS HOW MANY OF EACH COIN OR CASH TO GIVE BACK, USING AS FEW AS POSSIBLE"""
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


price = float(input("Price (€): "))
paid = float(input("Paid (€): "))

result = change_for(price, paid)
if result is None:
    print("Not enough money paid!")
else:
    print(f"Change: {result}")

