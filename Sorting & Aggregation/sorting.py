#sorting data
#SORTING DATA 1 COLUMN sort_values()
#df.sort_values(by="Column Name", True/False, inplace = True)

import pandas as pd

data = {
    "Name": ['Arjun', 'Varun', 'karan'],
    "Age": [28,34,22],
    "Salary": [10000,20000,30000]
}

df = pd.DataFrame(data)
df.sort_values(by="Age", ascending=True, inplace= True)
print("Sorted age by decending")
print(df)
