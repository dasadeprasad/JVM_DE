
import pandas as pd

def Transformation(df):
  print("Performing transformation on the extracted data...")
  print("\nStarting data transformation...")

#1. clean column names
  df.columns=df.columns.str.strip().str.lower()#.str.replace(' ', '_')

#2. remove leading and trailing spaces
  for col in ['customer_name', 'city', 'email']:
    if col in df.columns:
      df[col] = df[col].astype("string").str.strip()
      df[col] = df[col].replace("", pd.NA)

#3. Convert customer_id into numeric datatype   
  df['customer_id']=pd.to_numeric(df['customer_id'], errors='coerce') 

#4.Convert updated_at into datetime
  df['updated_at']=pd.to_datetime(df['updated_at'], errors='coerce')

#5.Remove invalid customer IDs and timestamps
  df=df.dropna(subset=['customer_id', 'updated_at']).copy()
  df = df[df["customer_id"] > 0].copy()
  df["customer_id"] = df["customer_id"].astype(int)

#6. Handle missing values.
  df["customer_name"]=df["customer_name"].fillna("Unknown")
  df["city"]=df["city"].fillna("Unknown")
  if "email" in df.columns:
    df["email"] = df["email"].fillna("Not Provided").str.lower()

#7. Remove duplicate customer IDs(keep latest timestamp)
#   Keep the record with the latest timestamp
  df=df.sort_values('updated_at')
  df=df.drop_duplicates(subset='customer_id', keep='last')


#8.Reset Index
  df=df.reset_index(drop=True)

  print("\nTransformation completed successfully!")
  print("\nCleaned Data:")
  print(df)

  #print("\nData Types:")
  #print(df.dtypes)

# Sort rows by customer_id (101, 102, 103, 104) and reset row numbers
#df = df.sort_values(by="customer_id", ascending=True).reset_index(drop=True)

  return df



#Test transformation
if __name__ == "__main__":
   
   from Extract import extract_data
   extracted_df=extract_data()
   transformed_df=Transformation(extracted_df)

