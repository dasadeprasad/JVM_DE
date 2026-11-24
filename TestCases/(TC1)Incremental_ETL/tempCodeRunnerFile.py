from Database import get_database_connection
import pandas as pd 
from sqlalchemy import text



def Load_data(df):
    engine=get_database_connection()

    try:
    # Get the latest timestamp and existing IDs from MySQL
        existing_df=pd.readsql("SELECT Customer_id, updated_at FROM Customers", engine)
        last_timestamp=existing_df['updated_at'].max()

    # Keep only records newer than the last loaded timestamp and not already in MySQL
        if pd.notna(last_timestamp):
            new_df=df[
            df['updated_at']>last_timestamp & ~df['customer_id'].isin(existing_df['customer_id'])
                     ]
        else: 
            new_df=df

    except Exception:
    # If the 'customers' table does not exist yet, all records are new
        new_df = df

    if new_df.empty:
          print("No new records to load.")
    
          return 0    

    new_df.to_sql("customers", engine, if_exists="append", index=False)
    print(f"Loaded {len(new_df)} new record(s) into MySQL successfully!")
    return len(new_df)  