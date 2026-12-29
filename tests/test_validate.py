import pytest

from mandi_ingest.validate import REQUIRED_COLUMNS, missing_columns, price_order_ok


@pytest.mark.parametrize(
    "columns, expected",
    [
        (REQUIRED_COLUMNS, []),
        (REQUIRED_COLUMNS + ["extra_column"], []),
        ([c for c in REQUIRED_COLUMNS if c != "modal_price"], ["modal_price"]),
        ([], REQUIRED_COLUMNS),
        (
            [c for c in REQUIRED_COLUMNS if c != "market"] + ["Market"],
            ["market"],
        ),
    ],
)
def test_missing_columns(columns, expected):
    assert missing_columns(columns) == expected


@pytest.mark.parametrize(
    "min_price, modal_price, max_price, expected",
    [
        (1000, 1500, 2000, True),
        (1500, 1500, 1500, True),
        (2000, 1500, 2500, False),
        (1000, 2500, 2000, False),
        (1000.5, 1200.0, 1300.25, True),
    ],
)
def test_price_order_ok(min_price, modal_price, max_price, expected):
    assert price_order_ok(min_price, modal_price, max_price) == expected


def test_price_order_rejects_negative():
    with pytest.raises(ValueError):
        price_order_ok(-1, 1500, 2000)
