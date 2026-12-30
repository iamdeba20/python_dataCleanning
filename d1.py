import pandas as pd
data = {
    "Name": ["Rahul", "Priya", "Amit", "Rahul"],
    "Age": [22, 25, None, 22],
    "City": ["Delhi", "Mumbai", "Pune", "Delhi"],
    "Salary": [30000, 45000, 50000, 30000]
}
df=pd.DataFrame(data)
mean=df["Age"].mean()
df["Age"]=df["Age"].fillna(mean)
#df.dropna(inplace=True)
#print(df[df["Salary"]>40000])
print(df.loc[df["Age"]>22,["Name","City"]])
#print(df)