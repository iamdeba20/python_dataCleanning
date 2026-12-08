import pandas as pd
data = {
    "Name": ["Rahul", "Priya", "Amit", "Rahul"],
    "Age": [22, 25, None, 22],
    "City": ["Delhi", "Mumbai", "Pune", "Delhi"],
    "Salary": [30000, 45000, 50000, 30000]
}
df=pd.DataFrame(data)
#print(df)
#print(df.head())
#print(df.info())
#print(df.describe())
#print(df.isnull().sum())
#print(df.shape)
#print(df.columns)
#print(df.head(3))
#print(df.shape)
#print(df[["Name","Salary"]])
#print(df.isnull().sum())
print(df["City"].unique())