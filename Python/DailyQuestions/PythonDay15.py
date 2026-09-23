#1 How to Add a Column to a Pandas DataFrame
 
df['New_Column'] = [1, 2, 3]

# Inserts at index position 1
df.insert(1, 'New_Column', [1, 2, 3]) 


#2 How to Add an Index, Row, or Column to a Pandas DataFrame

#Add a Column: Use df['New_Col'] = values.
#Add a Row: Use the .loc[] indexer

df.loc['New_Row_Index'] = [val1, val2, val3]

df = df.set_index('Column_Name')


#3.How to Delete Indices, Rows, or Columns From a Pandas DataFrame

# The drop() method is the primary tool for deleting data.

df = df.drop('Column_Name', axis=1)
# Alternative: df.drop(columns=['Col1', 'Col2'])

# Delete Rows: Specify axis=0 (default) or use the index parameter
df = df.drop('Row_Index', axis=0)

# Delete/Reset Index: To remove the index and turn it back into a standard column, use reset_index()

df = df.reset_index(drop=True) # drop=True discards the old index entirely


#4. How to Rename the Index or Columns of a Pandas DataFrame

# Rename Columns:
df = df.rename(columns={'Old_Name': 'New_Name'})

# Rename Index:
df = df.rename(index={'Old_Idx': 'New_Idx'})


#5. How to Convert a NumPy Array to a DataFrame of a Given Shape
# You pass the NumPy array into the pd.DataFrame() constructor.
# If you need to change its shape first, use NumPy's .reshape() method.

import numpy as np
import pandas as pd

# 1. Create a flat array of 12 elements
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

# 2. Reshape to a 4x3 matrix and convert to DataFrame
df = pd.DataFrame(arr.reshape(4, 3), columns=['A', 'B', 'C'])


#6. What is a Pandas NumPy Array

# There is no distinct data structure called a "Pandas NumPy array." Instead, 
# this phrase refers to the fact that Pandas is built directly on top of NumPy.
# - A Pandas Series or DataFrame stores its underlying data in NumPy arrays (np.ndarray).
# - You can instantly access this underlying array from any DataFrame 
# or Series using the .values or .to_numpy() propert


#7 How to Convert a DataFrame into an Excel File

#Use the to_excel() method. 
#You will need the openpyxl library installed in your environment

df.to_excel('output_file.xlsx', index=False) 
# index=False prevents writing row numbers


#8 How to Sort a DataFrame
# You can sort a DataFrame by its values or by its index.

df = df.sort_values(by='Column_Name', ascending=True) #sort by value

df = df.sort_index(ascending=False) #sort by index


#9 Define GroupBy in Pandas
"""
GroupBy is a powerful feature that allows you to split your
data into distinct groups based on specific criteria, 
apply a function (like a sum, average, or count), and combine the results.

Split: Breaks the DataFrame into groups based on a column's values.
Apply: Computes an aggregate statistic (e.g., .mean(), .sum()) for each group.
Combine: Merges the results back into a new summary DataFrame

"""
# Example: Find the average salary for each department
df.groupby('Department')['Salary'].mean()


#10 Define Reindexing

# - Reindexing in Pandas means altering the row or 
#   column labels of a DataFrame to match a new specified set of labels.

# When you use the reindex() method:
# -Labels that match existing data retain their values.
# -Brand new labels that did not exist before are inserted, and their missing values are filled with NaN 
#  (or a default value of your choice).
# -Labels omitted from the new list are removed from the final output.

# Conforms the DataFrame to a specific new order of row labels
df = df.reindex(['row_a', 'row_b', 'row_c'])
