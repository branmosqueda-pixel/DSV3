import pandas as pd
from ds_senior.data_quality import clean_sales, validate_sales_schema

def test_validate_detects_duplicates_and_negative_quantity():
    df = pd.DataFrame({
        'transaction_id':['T1','T1'], 'date':['2025-01-01']*2,
        'store_id':['S1']*2, 'customer_id':['C1']*2, 'product_id':['P1']*2,
        'quantity':[1,-2], 'unit_price':[100,100], 'net_sales':[116,-232]
    })
    errors = validate_sales_schema(df)
    assert any('Duplicate' in x for x in errors)
    assert any('Non-positive' in x for x in errors)

def test_clean_sales_keeps_valid_record():
    df = pd.DataFrame({
        'transaction_id':['T1','T2'], 'date':['2025-01-01','bad'],
        'store_id':['S1','S2'], 'customer_id':['C1','C2'], 'product_id':['P1','P2'],
        'quantity':[1,2], 'unit_price':[100,200], 'net_sales':[116,464]
    })
    result = clean_sales(df)
    assert result['transaction_id'].tolist() == ['T1']
