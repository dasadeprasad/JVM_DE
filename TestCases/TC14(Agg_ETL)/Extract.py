import pandas as pd
from  Database import get_connection

def extract_data():

    engine=get_connection()

    query="""
            SELECT 
                sale_id,
                product_id,
                sale_date,
                qty,
                amount
             FROM sales   
          """

    df=pd.read_sql(query, engine)

    print("Data extracted successfully")
    print(df.head())

    return df    