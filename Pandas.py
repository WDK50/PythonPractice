import pandas as pd

# Read data from a CSV file into a DataFrame
df = pd.read_csv('employ.csv')
print(df,'\n\n')
# After processing, write results back out
df.to_csv('employ.csv', index=False)
print(df,'\n\n')

# Show the first 5 rows to inspect column names & sample values
print(df.head(3),'\n\n')

# Show the last 3 rows to verify end-of-file records
print(df.tail(3),'\n\n')

print("Info")
# Summary of data types, non-null counts
df.info()

print("Describe")
# Statistical summary for numeric columns
df.describe()

# Number of rows & columns
print("Shape:",df.shape)        # e.g. (1200, 8)

# Column labels
print("Colums: ",df.columns)      # e.g. Index(['Date','Region','Sales',...])

# Data types per column
print("Datatype: ",df.dtypes)

print(df.loc[[0,2]],'\n')

del df['dept']
print(df.head(10))

df.loc[2,'salary'] = 88000
print(df)