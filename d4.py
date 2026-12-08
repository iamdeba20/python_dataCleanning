import pandas as pd
import numpy as np

data = {
    "Student": ["Aman", "Riya", "Karan", "Neha", "Arjun"],
    "Age": [20, np.nan, 22, 21, np.nan],
    "Marks": [85, 90, np.nan, 78, 95],
    "Department": ["CSE", "IT", None, "CSE", "IT"]
}

df = pd.DataFrame(data)
mean_age=df["Age"].mean()
print(df.isnull().sum())
print(mean_age)
meadian_age=df["Age"].median()
df["Age"]=df["Age"].fillna(meadian_age)
mean_mark=df["Marks"].mean()
df["Marks"]=df["Marks"].fillna(mean_mark)
df["Department"]=df["Department"].fillna(df["Department"].mode()[0])
print(df)
print(df.isnull().sum())