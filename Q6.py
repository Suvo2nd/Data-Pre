#6. Write a Python program to import a .csv file using pandas dataframe.List out the column names and datatypes. Sort the dataframe created in question 3 using the marks obtained in Mathematics.


import pandas as pd

# Import the .csv file as a pandas DataFrame
df = pd.read_csv('example.csv')

# List out the column names and datatypes
print("Column Names:\n", list(df.columns))
print("\nDatatypes:\n", df.dtypes)

# Sort the DataFrame using the marks obtained in Mathematics
df = df.sort_values(by='Math', ascending=False)

# Print the sorted DataFrame
print("\nSorted DataFrame:\n", df)