from __future__ import annotations
import pandas as pd

REQUIRED_SALES_COLUMNS = {
    'transaction_id','date','store_id','customer_id','product_id',
    'quantity','unit_price','net_sales'
}

def validate_sales_schema(df: pd.DataFrame) -> list[str]:
    """Return human-readable schema and business-rule violations."""
    errors: list[str] = []
    missing = REQUIRED_SALES_COLUMNS - set(df.columns)
    if missing:
        errors.append(f'Missing columns: {sorted(missing)}')
        return errors
    if df['transaction_id'].duplicated().any():
        errors.append('Duplicate transaction_id values found')
    qty = pd.to_numeric(df['quantity'], errors='coerce')
    if qty.isna().any():
        errors.append('Non-numeric quantity values found')
    if (qty.dropna() <= 0).any():
        errors.append('Non-positive quantity values found')
    return errors


def clean_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Apply explicit conservative cleaning rules for the training dataset."""
    out = df.copy()
    out['date'] = pd.to_datetime(out['date'], errors='coerce')
    out['quantity'] = pd.to_numeric(out['quantity'], errors='coerce')
    out['unit_price'] = pd.to_numeric(out['unit_price'], errors='coerce')
    out = out.drop_duplicates(subset=['transaction_id'])
    out = out[out['date'].notna() & out['quantity'].gt(0) & out['unit_price'].gt(0)]
    out = out[out['store_id'].ne('UNKNOWN')]
    return out.reset_index(drop=True)
