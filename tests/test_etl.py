import pandas as pd

from etl import transform


def one_order(**changes):
    row = {"order_id": 1, "order_date": "2026-01-05", "customer": "Mona",
           "city": " cairo ", "product": "Webcam", "quantity": 2,
           "unit_price": "1,200"}
    row.update(changes)
    return pd.DataFrame([row])


def test_city_is_standardized():
    assert transform(one_order())["city"].iloc[0] == "Cairo"


def test_negative_quantity_is_removed():
    assert len(transform(one_order(quantity=-1))) == 0


def test_price_with_comma_is_not_lost():
    assert transform(one_order())["total"].iloc[0] == 2400
