# Sales ETL

Reads `data/sales_raw.csv`, cleans it and writes `output/sales_clean.csv`.

## Run

    pip install -r requirements.txt
    python etl.py

## Cleaning rules

- exact duplicate rows are removed
- city names are trimmed and title-cased; empty city becomes `Unknown`
- orders with empty, zero or negative quantity are removed
- orders with an invalid order_date are removed
- the pipeline stops if a data quality check fails

The data is synthetic.
