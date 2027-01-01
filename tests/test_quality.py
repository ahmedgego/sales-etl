import pandas as pd

from quality import check, check_columns


def good():
    return pd.DataFrame([{"order_id": 1, "order_date": "2026-01-05",
                          "customer": "Mona", "city": "Cairo",
                          "product": "Webcam", "quantity": 2,
                          "unit_price": 1200}])


def test_good_data_passes():
    assert check_columns(good()) == []
    assert check(good()) == []


def test_missing_column_is_reported():
    assert check_columns(good().drop(columns=["city"]))


def test_duplicate_order_id_is_reported():
    df = pd.concat([good(), good()])
    assert "duplicate order_id: 1" in check(df)


def test_invalid_date_is_reported():
    df = good()
    df["order_date"] = "2026-13-05"
    assert "invalid dates: 1" in check(df)
