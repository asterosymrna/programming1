def is_student(amount: float, customer: str, hour: int) -> bool:
    return customer == "student"


def apply_student(amount: float, customer: str, hour: int) -> float:
    return amount * 0.90


def is_staff(amount: float, customer: str, hour: int) -> bool:
    return customer == "staff"


def apply_staff(amount: float, customer: str, hour: int) -> float:
    return amount * 0.75


def is_happy_hour(amount: float, customer: str, hour: int) -> bool:
    return 15 <= hour <= 17


def apply_happy_hour(amount: float, customer: str, hour: int) -> float:
    return amount * 0.85


def is_big_spender(amount: float, customer: str, hour: int) -> bool:
    return amount >= 20


def apply_big_spender(amount: float, customer: str, hour: int) -> float:
    return amount - 2


STEPS = [
    ("Student discount (-10%)", is_student, apply_student),
    ("Staff discount (-25%)", is_staff, apply_staff),
    ("Happy hour (-15%)", is_happy_hour, apply_happy_hour),
    ("Big-spender bonus (-2.00 €)", is_big_spender, apply_big_spender),
]


def format_line(label: str, delta: float, new: float) -> str:
    return f" - {label}: -{delta:.2f} € → {new:.2f} €"


def explain_price(subtotal: float, customer: str, hour: int) -> str:
    """RETURNS AN EXPLANATION OF HOW THE FINAL PRICE IS CALCULATED"""
    if subtotal == 0:
        return "Subtotal: 0.00 €\nFINAL: 0.00 €"

    lines = [f"Subtotal: {subtotal:.2f} €"]
    running = subtotal

    for label, applies, apply in STEPS:
        if applies(running, customer, hour):
            new = apply(running, customer, hour)
            delta = round(running - new, 2)
            lines.append(format_line(label, delta, new))
            running = new

    new = running * 1.19
    lines.append(f" + VAT (19%): +{new - running:.2f} € → {new:.2f} €")
    running = new

    lines.append(f"FINAL: {running:.2f} €")
    return "\n".join(lines)


print(explain_price(30.00, "student", 16))
print(explain_price(10.00, "regular", 10))
print(explain_price(10.00, "student", 16))
print(explain_price(30.00, "staff", 16))
print(explain_price(0.00, "student", 16))
