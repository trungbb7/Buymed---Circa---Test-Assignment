import json, sys


def validate_value(value):
    if isinstance(value, bool):
        return False
    if isinstance(value, int) and (0 <= value <= 1_000_000_000):
        return True
    return False


def solve(x):
    subtotal = x.get("subtotal", None)
    shipping = x.get("shipping", None)
    eligible = x.get("eligible", None)
    voucher_discount = 0

    error = None
    # Validate input
    if not (
        validate_value(subtotal)
        and validate_value(shipping)
        and validate_value(eligible)
    ):
        error = "INVALID_INPUT"

    elif eligible > subtotal:
        error = "INVALID_INPUT"

    if error is not None:
        return {"id": x["id"], "error": error}

    automatic_discount = 0
    if subtotal >= 990000:
        shipping = 0

    if eligible > 460000:
        automatic_discount = min((11 * subtotal) // 100, 80000)

    total = subtotal - automatic_discount - voucher_discount + shipping

    return {
        "id": x["id"],
        "automatic_discount": automatic_discount,
        "voucher_discount": voucher_discount,
        "shipping": shipping,
        "total": total,
    }


if __name__ == "__main__":
    rows = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else json.load(sys.stdin)
    print(json.dumps([solve(x) for x in rows]))
