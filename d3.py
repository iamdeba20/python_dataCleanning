import pandas as pd
import numpy as np
data={
    "day":["monday","tuesday","wednesday","thursday","friday"],
    "tempreture":[30,np.nan,32,np.nan,35]
}
df=pd.DataFrame(data)
#df["tempreture"]=df["tempreture"].ffill() #ffill(forward fill)
#df["tempreture"]=df["tempreture"].bfill() #bfill(backward fill)
mean_temp=df["tempreture"].mean()
df["tempreture"]=df["tempreture"].fillna(mean_temp) #filling the missing value with the mean
print(df)

