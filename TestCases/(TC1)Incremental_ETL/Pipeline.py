from Database import get_database_connection
from Main import run_etl_pipeline
import pandas as pd
from sqlalchemy import create_engine,URL,text


def test_incremental_etl():
  engine = get_database_connection()

  print("--- Run 1: Initial Load ---")
  first_load = run_etl_pipeline(["Customers.csv"])
  count_after_run1 = pd.read_sql(
      "SELECT COUNT(*) AS cnt FROM customers", engine)["cnt"][0]

  print("\n--- Run 2: Re-running Same Data (Duplicate Prevention Check) ---")
  second_load = run_etl_pipeline(["Customers.csv"])
  count_after_run2 = pd.read_sql(
      "SELECT COUNT(*) AS cnt FROM customers", engine)["cnt"][0]


  assert second_load == 0, f"Expected 0 records on re-run, got {second_load}"
  assert (count_after_run1 == count_after_run2),"Duplicate records were inserted!"
  print(f"\nTEST PASSED: {count_after_run2} unique rows in MySQL; 0 duplicates added on re-run."
       )


if __name__ == "__main__":
  test_incremental_etl()
