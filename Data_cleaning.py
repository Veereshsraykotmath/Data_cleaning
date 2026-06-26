import pandas as pd
df=pd.read_csv("melb_data.csv")
print("head:",df.head())
print("tail:",df.tail())
print("info:",df.info())
print("null values:",df.isnull().sum())
print("duplicate values:",df.duplicated().sum())



df=df.drop(['Price','Distance','Postcode','Lattitude','Longtitude','Address','Bedroom2','Bathroom'],axis=1)
print("head:",df.head())
print(df.columns)