import pandas as pd

REQUIRED = ["order_id", "order_date", "customer", "city",
            "product", "quantity", "unit_price"]


def check_columns(df):
    missing = [c for c in REQUIRED if c not in df.columns]
    return [f"missing columns: {missing}"] if missing else []


def check(df):
    problems = []
    empty = int(df[REQUIRED].isna().sum().sum())
    if empty:
        problems.append(f"empty values: {empty}")
    duplicated = int(df["order_id"].duplicated().sum())
    if duplicated:
        problems.append(f"duplicate order_id: {duplicated}")
    dates = pd.to_datetime(df["order_date"], format="%Y-%m-%d", errors="coerce")
    if dates.isna().sum():
        problems.append(f"invalid dates: {int(dates.isna().sum())}")
    return problems
