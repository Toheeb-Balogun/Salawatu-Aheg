import pandas as pd

df = pd.read_csv("CSV Files/Interview sample.csv")

print(df.head())
print(df["NSI_CUST_FIRST_NAME"].value_counts())

print(df.isnull().sum())
print("MAIN BRANCH VERSION")
print(df.shape)