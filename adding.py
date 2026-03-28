import pandas as pd

data = {
    "Name": ['Ram','Shyam','Nikhil','Pukar','Hasan','pankaj','Prashant','Prateek'],
    "Age": [20,23,20,21,25,45,55,34],
    "Salary": [50000,60000,30000,40000,55000,45000,35000,65000],
    "Performance Score": [85,98,65,66,74,83,85,80]
}

df = pd.DataFrame(data)
print(df)

df["bonus"] = df['Salary'] * 0.1
print(df)

#using insert()
# df.insert(loc, "Column_Name", some_data)
df.insert(0,"Employee ID",[10,20,30,40,50,60,70,80])
print(df)