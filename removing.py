import pandas as pd

data = {
    "Name": ['Ram','Shyam','Nikhil','Pukar','Hasan','pankaj','Prashant','Prateek'],
    "Age": [20,23,20,21,25,45,55,34],
    "Salary": [50000,60000,30000,40000,55000,45000,35000,65000],
    "Performance Score": [85,98,65,66,74,83,85,80]
}

df = pd.DataFrame(data)
print(df)

#df.drop(columns = ["ColumnName"], inplace=True)
print("Modified Data")
df.drop(columns=["Performance Score","Age"], inplace=True)
print(df)
