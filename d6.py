import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Rahul", "Amit", "Priya", "Sneha"],
    "Age": [22, 23, 22, 21, 23, 24],
    "Department": ["CSE", "IT", "CSE", "ECE", "IT", "CSE"],
    "Marks": [85, 90, 85, 78, 90, 88]
}

df = pd.DataFrame(data)

print(df)
print(df.duplicated())
print(df.duplicated().sum())
#to find actual duplicated records
print(df[df.duplicated()])
#clean_df=df.drop_duplicates(keep=False)
#print(clean_df)
#print(df)
print(df.drop_duplicates(subset=["Name"],keep="first"))