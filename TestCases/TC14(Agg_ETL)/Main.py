import sqlalchemy
import logging
import os

from Extract import extract_data
from Transform import transform_data
from Load import load_data

#create logs folder
#os.mkdir('logs', exists_ok=True)

#configure logging
logging.basicConfig(
    filename='logs/ETL.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def run_pipeline():
    try:
        logging.info("ETL pipeline started")

        # Extract data
        df = extract_data()

        # Transform data
        transformed_df = transform_data(df)

        # Load data
        load_data(transformed_df)

        logging.info("ETL pipeline completed successfully")

    except Exception as e:
        logging.error(f"ETL pipeline failed: {e}")
        raise


if __name__== '__main__':
 run_pipeline()
