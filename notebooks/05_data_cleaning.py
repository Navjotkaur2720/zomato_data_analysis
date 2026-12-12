import pandas as pd
import numpy as np

df = pd.read_csv("dataset/zomato_cleaned_4.csv")

print("Latest Cleaned Dataset Loaded!")
print(df.shape)

print("\nLocation Data Type:")
print(df['location'].dtype)

print("\nMissing Location Values:")
print(df['location'].isnull().sum())

print("\nTop 20 Locations:")
print(df['location'].value_counts().head(20))

print("\nUnique Locations:")
print(df['location'].nunique())

df['location'] = df['location'].fillna('Unknown')

print("\nMissing Locations After Cleaning:")
print(df['location'].isnull().sum())

df.to_csv("dataset/zomato_cleaned_5.csv", index=False)
print("\nDataset saved successfully!")
