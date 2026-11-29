import pandas as pd

from Database import get_connection
from extract_api import extract_location
from transform import transform_data
from load import load_data


# Step 1: Connect to MySQL
engine = get_connection()

# Step 2: Extract internal data
customers = pd.read_sql(
    "SELECT * FROM customers",
    engine
)

# Step 3: Fetch external API data
locations = []

for city in customers["city"].dropna().unique():

    location = extract_location(city)

    if location:
        locations.append(location)

# Step 4: Transform and merge
enriched_data = transform_data(
    customers,
    locations
)

# Step 5: Load into MySQL
load_data(enriched_data, engine)

# Step 6: Display output
print(enriched_data)

engine.dispose()