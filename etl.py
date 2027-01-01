# Sales ETL: reads the raw sales CSV and writes a clean CSV
import sys
from pathlib import Path

import pandas as pd

from quality import check, check_columns

INPUT_PATH = "data/sales_raw.csv"
OUTPUT_PATH = "output/sales_clean.csv"


def extract(path):
    return pd.read_csv(path)


def clean_city(df):
    df = df.copy()
    df["city"] = df["city"].str.strip().str.title().fillna("Unknown")
    return df


def clean_quantity(df):
    # empty, zero and negative quantities are not valid orders
    return df[df["quantity"] > 0]


def clean_price(df):
    df = df.copy()
    text = df["unit_price"].astype(str).str.replace(",", "")
    df["unit_price"] = pd.to_numeric(text)
    return df


def add_total(df):
    df = df.copy()
    df["total"] = df["quantity"] * df["unit_price"]
    return df


def clean_date(df):
    parsed = pd.to_datetime(df["order_date"], format="%Y-%m-%d", errors="coerce")
    return df[parsed.notna()]


def transform(df):
    df = clean_city(df)
    df = df.drop_duplicates()
    df = clean_quantity(df)
    df = clean_date(df)
    df = clean_price(df)
    df = add_total(df)
    return df


def load(df, path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)


def main():
    raw = extract(INPUT_PATH)
    stop_if(check_columns(raw))
    clean = transform(raw)
    stop_if(check(clean))
    load(clean, OUTPUT_PATH)
    print(f"Rows in : {len(raw)}")
    print(f"Rows out: {len(clean)}")
    print(f"Revenue : {clean['total'].sum():,.0f}")


def stop_if(problems):
    if problems:
        for p in problems:
            print(f"QUALITY FAILED -> {p}")
        sys.exit(1)


if __name__ == "__main__":
    main()
