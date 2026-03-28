import pandas as pd

data = {
    "Name": ['Ram','Shyam','Nikhil','Pukar','Hasan','pankaj','Prashant','Prateek'],
    "Age": [20,23,20,21,25,45,55,34],
    "Salary": [50000,60000,30000,40000,55000,45000,35000,65000],
    "Performance Score": [85,98,65,66,74,83,85,80]
}

df = pd.DataFrame(data)

high_salary = df[df['Salary'] > 50000]
print('Employees with salary > 50000')
print(high_salary)

#filtering rows salary > 50k & age > 30
filtered = df[(df['Age'] > 30) & (df['Salary'] > 50000)]
print('Employees with salary > 50k & age > 30')
print(filtered)

#using OR condition
filtered_or = df[(df['Age'] > 35) | (df["Performance Score"] > 90 )]
print('Employees older than 35 or performance score > 90')
print(filtered_or)