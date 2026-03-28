#fillna()
#fillna(value, inplace=True)

import pandas as pd

data = {
    "Name": ['Ram',None,'Nikhil','Pukar','Hasan','pankaj','Prashant','Prateek'],
    "Age": [20,None,20,21,25,45,55,34],
    "Salary": [50000,None,30000,40000,55000,45000,35000,65000],
    "Performance Score": [85,None,65,66,74,83,85,80]
}

df = pd.DataFrame(data)
print(df)

# df.fillna(0, inplace=True)

df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())
print(df)