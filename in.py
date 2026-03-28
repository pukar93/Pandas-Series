import pandas as pd


data = {
    "Name":['Ram','Shyam','Nikhil'],
    "Age":[10,20,30],
    "City":["Nagpur","Mumbai","Delhi"]
}

df = pd.DataFrame(data)

print("Displaying the info of the data set")
print(df.info())
