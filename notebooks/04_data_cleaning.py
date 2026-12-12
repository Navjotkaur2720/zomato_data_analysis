import pandas as pd
import numpy as np

df = pd.read_csv("dataset/zomato_cleaned_3.csv")

print("Latest Cleaned Dataset Loaded!")
print(df.shape)

print("\nPhone Data Type:")
print(df['phone'].dtype)

print("\nMissing Phone Values:")
print(df['phone'].isnull().sum())

print("\nSample Phone Values:")
print(df['phone'].head(15))

print("\nUnique Phone Values:")
print(df['phone'].nunique())

df['phone'] = df['phone'].fillna('Unknown')

print("\nMissing Phone Values After Cleaning:")
print(df['phone'].isnull().sum())

df.to_csv("dataset/zomato_cleaned_4.csv", index=False)
print("\nDataset saved successfully!")