import pandas as pd
import numpy as np

df = pd.read_csv("dataset/zomato_cleaned_5.csv")

print("Latest Cleaned Dataset Loaded!")
print(df.shape)

print("\nCuisines Data Type:")
print(df['cuisines'].dtype)

print("\nMissing Cuisines:")
print(df['cuisines'].isnull().sum())

print("\nSample Cuisines:")
print(df['cuisines'].head(10))

print("\nUnique Cuisines Count:")
print(df['cuisines'].nunique())

print("\nTop 20 Cuisines:")
print(df['cuisines'].value_counts().head(20))

df['cuisines'] = df['cuisines'].fillna('Unknown')

print("\nMissing Cuisines After Cleaning:")
print(df['cuisines'].isnull().sum())

df.to_csv("dataset/zomato_cleaned_6.csv", index=False)
print("\nDataset saved successfully!")