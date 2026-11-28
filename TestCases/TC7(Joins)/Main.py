
'''
from Database import engine

with engine.connect() as connection:
    print("Python connected to MySQL database!")
'''


import pandas as pd
from Database import engine

query = """
SELECT
    s.sale_id,
    c.customer_name,
    c.city,
    p.product_name,
    p.category,
    s.qty,
    s.amount,
    s.sale_date
FROM sales s
INNER JOIN customers c
    ON s.customer_id = c.customer_id
INNER JOIN products p
    ON s.product_id = p.product_id """

# Execute SQL query using Pandas
df = pd.read_sql(query, engine)

# Display result
print(df)
