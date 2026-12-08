import pandas as pd
import numpy as np

data = {
    "Name": ["Rahul", "Priya", "Amit", "Sneha", "Rohan", "Karan"],
    "Age": [22, 24, np.nan, 23, 25, 21],
    "Marks": [85, 90, 78, np.nan, 88, 95],
    "Department": ["CSE", "IT", "CSE", "ECE", "IT", "CSE"],
    "City": ["Delhi", "Mumbai", "Pune", "Delhi", None, "Mumbai"]
}

df = pd.DataFrame(data)
print(df.head())
print(df.tail(3))
print(df.shape)
print(df.columns)
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df["Department"].unique())
print(df[["Name","Marks"]])
print(df[df["Marks"]>85])
print(df.iloc[2])

print(df[df["Age"]>22])
print(df[df["Department"]=="CSE"])