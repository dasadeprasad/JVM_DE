import pandas as pd

def transform_data(df):
    df = df.copy()
    
    #Convert date and numeric columns
    df['sale_date']=pd.to_datetime(df['sale_date'],errors='coerce')
    df['qty']=pd.to_numeric(df['qty'],errors='coerce')
    df['amount']=pd.to_numeric(df['amount'],errors='coerce')

    #remove invalid records
    df=df.dropna(
        subset=['sale_id','product_id','sale_date','qty','amount'])

    #group by date and product
    result = (
    df.groupby(['sale_date', 'product_id'], as_index=False)
    .agg(
        total_orders=('sale_id', 'nunique'),
        total_quantity=('qty', 'sum'),
        total_sales=('amount', 'sum'))
               )

    #calculate average order value
    result['average_order_value']=(result['total_sales']/result['total_orders'])

    print("Data transformed successfully")
    print(result.head())

    return result