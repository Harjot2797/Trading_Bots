VALID_SIDES = ["BUY", "SELL"]
VALID_TYPES = ["MARKET", "LIMIT"]


def validate_side(side):

    side = side.upper()

    if side not in VALID_SIDES:
        raise ValueError(
            f"Side must be one of {VALID_SIDES}"
        )

    return side


def validate_order_type(order_type):

    order_type = order_type.upper()

    if order_type not in VALID_TYPES:
        raise ValueError(
            f"Order type must be one of {VALID_TYPES}"
        )

    return order_type


def validate_quantity(quantity):

    qty = float(quantity)

    if qty <= 0:
        raise ValueError(
            "Quantity must be greater than zero"
        )

    return qty


def validate_price(price):

    if price is None:
        return None

    value = float(price)

    if value <= 0:
        raise ValueError(
            "Price must be greater than zero"
        )

    return value