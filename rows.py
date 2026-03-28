#head() tail()
#head() 5
#tail() 5

import pandas as pd


df = pd.read_json("/Users/pukarkumar/Documents/Pandas/sample_Data.json")

print("Show first 10 rows")
print(df.head(10))

print("Show last 10 rows")
print(df.tail(10))