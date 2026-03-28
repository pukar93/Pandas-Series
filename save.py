import pandas as pd

data = {
    "Name":['Ram','Shyam','Nikhil'],
    "Age":[10,20,30],
    "City":["Nagpur","Mumbai","Delhi"]
}

df = pd.DataFrame(data)
print(df)

# df.to_csv("Output.csv", index=False)
# df.to_json("Output2.json", index=False)
df.to_excel("Output.xlsx",index=False)