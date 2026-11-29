import pandas as pd

def transform_data(customers, locations):

    location_df = pd.DataFrame(locations)

    enriched_df = pd.merge(
        customers,
        location_df,
        left_on="city",
        right_on="city",
        how="left"
    )

    return enriched_df