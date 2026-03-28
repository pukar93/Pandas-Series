#df.merge(df1, df2, on="Column_Name", rows"type of join")
import pandas as pd
#Customer dataframe
df_Customers = pd.DataFrame({
    'CustomerID': [1,2,3],
    'Name': ['Ramesh','Suresh','Kalpesh']
})

#order dataframe 
df_orders = pd.DataFrame({
    'CustomerID': [1,2,4],
    'OrderAmount': [250,450,350]

})

#merge
df_merged = pd.merge(df_Customers, df_orders, on="CustomerID", how="outer")
print("inner join")
print(df_merged)

"""
1df = n rows
2df = n rows
m * n rows
"""