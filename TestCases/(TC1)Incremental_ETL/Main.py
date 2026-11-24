from Extract import extract_data
from Load import load_data
from Transform import Transformation


def run_etl_pipeline(csv_files=None):
  raw_df = extract_data(csv_files)
  clean_df = Transformation(raw_df)
  loaded_count = load_data(clean_df)
  return loaded_count


if __name__ == "__main__":
  run_etl_pipeline()

#run_etl_pipeline(["Customers.csv", "Customers_batch2.csv"])