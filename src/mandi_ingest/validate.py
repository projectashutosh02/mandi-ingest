REQUIRED_COLUMNS = [
    "state",
    "district",
    "market",
    "commodity",
    "arrival_date",
    "min_price",
    "max_price",
    "modal_price",
]


def missing_columns(columns):
    missing = []

    for column in REQUIRED_COLUMNS:
        if column not in columns:
            missing.append(column)

    return missing


def price_order_ok(min_price, modal_price, max_price):
    if min_price < 0 or modal_price < 0 or max_price < 0:
        raise ValueError("Prices cannot be negative")

    return min_price <= modal_price <= max_price
