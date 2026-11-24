from Database import get_database_connection
import pandas as pd 
from sqlalchemy import text


def load_data(df, table_name="Customers"):
# 1. Stop early if there is no data to load
    if df.empty:
        print("No data to load.")
        return 0

# 2. Create the target table if it does not exist
    create_table_sql = text(f"""
        CREATE TABLE IF NOT EXISTS {table_name}
          (
            customer_id INT PRIMARY KEY,
            customer_name VARCHAR(255),
            city VARCHAR(255),
            email VARCHAR(255),
            updated_at DATETIME
          );
                            """)

    
 # 3. Upsert query: Insert new rows, or update existing rows if newer
    upsert_sql = text(f"""
         INSERT INTO {table_name} (customer_id, customer_name, city, email, updated_at)
        VALUES (:customer_id, :customer_name, :city, :email, :updated_at) AS new
        ON DUPLICATE KEY UPDATE
            customer_name = IF(new.updated_at > {table_name}.updated_at, new.customer_name, {table_name}.customer_name),
            city          = IF(new.updated_at > {table_name}.updated_at, new.city, {table_name}.city),
            email         = IF(new.updated_at > {table_name}.updated_at, new.email, {table_name}.email),
            updated_at    = IF(new.updated_at > {table_name}.updated_at, new.updated_at, {table_name}.updated_at);
        """) 


# 4. Convert DataFrame rows into dictionaries for SQLAlchemy
    
    records = df.to_dict(orient="records")

# 5. Connect and run the upsert inside one safe transaction

    engine = get_database_connection()

    with engine.begin() as conn:
        conn.execute(create_table_sql)
        conn.execute(upsert_sql, records)    


 #6. sort the table by customer_id after upsert
        conn.execute(text(f"ALTER TABLE {table_name} ORDER BY customer_id;"))

       
    print(f"Upsert complete: {len(records)} record(s) processed in '{table_name}'.")
    return len(records)