
import pandas as pd

def extract_data(file_paths=None):
  
  # Default list of CSV files when Main.py passes None
  if file_paths is None:
    file_paths = ["Customers.csv"]

  df = []
  for path in file_paths:
    try:
      print(f"Extracting data from {path}...")
      temp_df = pd.read_csv(path)
      df.append(temp_df)

    except FileNotFoundError:
      print(f"Warning: {path} not found, skipping.")

  if not df:
    raise FileNotFoundError("No valid CSV files were extracted.")

  df = pd.concat(df, ignore_index=True)
  print(df)
  print(f"Data extracted successfully from {len(file_paths)} file(s)!")
  return df


# Test extraction
if __name__ == "__main__":
  extract_data(["Customers.csv"])
