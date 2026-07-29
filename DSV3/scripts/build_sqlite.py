from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'DATOS'
DB = DATA / 'database' / 'ds_senior.db'
TABLES = {
    'dim_product': 'wine_products.csv',
    'dim_store': 'wine_stores.csv',
    'dim_customer': 'wine_customers.csv',
    'dim_promotion': 'wine_promotions.csv',
    'fact_sales': 'wine_transactions_clean.csv',
    'fact_daily_sales': 'wine_daily_sales.csv',
    'fact_inventory': 'wine_inventory_weekly.csv',
    'marketing_ab_test': 'marketing_ab_test.csv',
    'fintech_loans': 'fintech_loans.csv',
    'survival_customers': 'survival_customers.csv',
}

with sqlite3.connect(DB) as conn:
    for table, filename in TABLES.items():
        df = pd.read_csv(DATA / 'clean' / filename)
        df.to_sql(table, conn, index=False, if_exists='replace')
    conn.executescript('''
    CREATE INDEX IF NOT EXISTS idx_fact_sales_date ON fact_sales(date);
    CREATE INDEX IF NOT EXISTS idx_fact_sales_customer ON fact_sales(customer_id);
    CREATE INDEX IF NOT EXISTS idx_fact_sales_product ON fact_sales(product_id);
    CREATE INDEX IF NOT EXISTS idx_fact_sales_store ON fact_sales(store_id);
    ''')
print(f'Built {DB}')
