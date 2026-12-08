import numpy as np
import pandas as pd
data={
    "name":["rahul","priya","amit","deb","sweety"],
    "age":[22,np.nan,24,25,68]
}
df=pd.DataFrame(data)
#print(df.isnull().sum())
#print(df.notnull())
#df.dropna(inplace=True)
#df.dropna(axis=0,inplace=True)
mean_age=df["age"].median()
df["age"]=df["age"].fillna(mean_age)
print(df)