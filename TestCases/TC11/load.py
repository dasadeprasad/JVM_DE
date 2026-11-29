import pandas as pd
from sqlalchemy import text

def load_data(df, engine):

    query = text("""
        INSERT INTO enriched_customers
        (customer_id, customer_name, city,
         latitude, longitude, country)

        VALUES
        (:customer_id, :customer_name, :city,
         :latitude, :longitude, :country)

        ON DUPLICATE KEY UPDATE
        latitude = VALUES(latitude),
        longitude = VALUES(longitude),
        country = VALUES(country)
    """)

    records = df.to_dict(orient="records")

    for record in records:
        for key, value in record.items():
            if pd.isna(value):
                record[key] = None

    with engine.begin() as connection:
        connection.execute(query, records)

    print("Enriched data loaded successfully!")