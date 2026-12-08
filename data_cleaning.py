import pandas as pd
import numpy as np
df=pd.read_csv("/Users/debaprasaddash/Downloads/sale.csv")
#print(df[["Order_ID","Customer Name"]])
print(df.iloc[0])
print(df[df["Total_Amount"]>50])