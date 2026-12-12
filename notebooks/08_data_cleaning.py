import pandas as pd
import numpy as np

df = pd.read_csv('dataset/zomato_cleaned_7.csv')

print("Missing location values:", df['location'].isnull().sum())
print("Unknown location values:", (df['location'] == 'Unknown').sum())

print("Latest Cleaned Dataset Loaded!")
print(df.shape)

print("\nListed In Type Data Type:")
print(df['listed_in(type)'].dtype)

print("\nMissing Values:")
print(df['listed_in(type)'].isnull().sum())

print("\nUnique Values:")
print(df['listed_in(type)'].unique())

print("\nValue Counts:")
print(df['listed_in(type)'].value_counts(dropna=False))

print("\nListed In City Data Type:")
print(df['listed_in(city)'].dtype)

print("\nMissing Values:")
print(df['listed_in(city)'].isnull().sum())

print("\nUnique Cities:")
print(df['listed_in(city)'].nunique())

print("\nCity Value Counts:")
print(df['listed_in(city)'].value_counts())

print("\nRestaurant Name Data Type:")
print(df['name'].dtype)

print("\nMissing Names:")
print(df['name'].isnull().sum())

print("\nUnique Restaurant Names:")
print(df['name'].nunique())

print("\nTop 20 Restaurant Names:")
print(df['name'].value_counts().head(20))

print("\nSample Names:")
print(df['name'].head(10))

print("\nAddress Data Type:")
print(df['address'].dtype)

print("\nMissing Addresses:")
print(df['address'].isnull().sum())

print("\nUnique Addresses:")
print(df['address'].nunique())

print("\nSample Addresses:")
print(df['address'].head(10))

print("\nURL Data Type:")
print(df['url'].dtype)

print("\nMissing URLs:")
print(df['url'].isnull().sum())

print("\nUnique URLs:")
print(df['url'].nunique())

print("\nSample URLs:")
print(df['url'].head(10))

print("\nFinal Dataset Shape:")
print(df.shape)

print("\nMissing Values in Each Column:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nFinal Data Types:")
print(df.dtypes)

df.to_csv("dataset/zomato_final_cleaned.csv", index=False)
print("\nFinal Cleaned Dataset Saved Successfully!")