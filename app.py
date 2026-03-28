import pandas as pd

#read data files into a dataframe

# df = pd.read_csv("/Users/pukarkumar/Documents/Pandas/sales_data_sample.csv", encoding="latin1")
# df = pd.read_excel("/Users/pukarkumar/Documents/Pandas/SampleSuperstore.xlsx")
df = pd.read_json("/Users/pukarkumar/Documents/Pandas/sample_Data.json")
print(df)

#gcsfs