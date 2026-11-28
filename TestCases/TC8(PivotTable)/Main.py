import pandas as pd
from  Database import engine

query = """
SELECT
    p.category,

    SUM(CASE WHEN MONTH(s.sale_date) = 1
        THEN s.amount ELSE 0 END) AS January,

    SUM(CASE WHEN MONTH(s.sale_date) = 2
        THEN s.amount ELSE 0 END) AS February,

    SUM(CASE WHEN MONTH(s.sale_date) = 3
        THEN s.amount ELSE 0 END) AS March,

    SUM(s.amount) AS Total_Sales

FROM sales s

JOIN products p
    ON s.product_id = p.product_id

WHERE YEAR(s.sale_date) = 2024

GROUP BY p.category;
"""

df = pd.read_sql(query, engine)

print(df)

# Export report
df.to_csv("monthly_sales_pivot.csv", index=False)

print("Pivot report exported successfully!")