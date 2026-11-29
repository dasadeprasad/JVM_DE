'''We will use ON DUPLICATE KEY UPDATE so that running the
 batch again does not create duplicate records'''

from Database import get_connection
from sqlalchemy import Engine, text


def load_data(df):

 if df.empty:
    print("No data to load")
    return

 engine=get_connection()

 query=text("""
          INSERT INTO daily_sales_analytics
        (
            sale_date,
            product_id,
            total_orders,
            total_quantity,
            total_sales,
            average_order_value
        )
        VALUES
        (
            :sale_date,
            :product_id,
            :total_orders,
            :total_quantity,
            :total_sales,
            :average_order_value
        )
            ON DUPLICATE KEY UPDATE
            total_orders = VALUES(total_orders),
            total_quantity = VALUES(total_quantity),
            total_sales = VALUES(total_sales),
            average_order_value = VALUES(average_order_value)
            """)


 records= df.to_dict(orient='records')

 with engine.begin() as connection:
    connection.execute(query, records)

 print("Data loaded successfully")