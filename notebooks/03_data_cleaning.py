import pandas as pd
import numpy as np

df = pd.read_csv("dataset/zomato_cleaned_2.csv")

print("Latest Cleaned Dataset Loaded!")
print(df.shape)

print("\nDish Liked Data Type:")
print(df['dish_liked'].dtype)

print("\nMissing Values:")
print(df['dish_liked'].isnull().sum())

print("\nSample Values:")
print(df['dish_liked'].head(10))

print("\nUnique Values Count:")
print(df['dish_liked'].nunique())

df['dish_liked'] = df['dish_liked'].fillna('Unknown')

print("\nMissing Values After Cleaning:")
print(df['dish_liked'].isnull().sum())

df.to_csv("dataset/zomato_cleaned_3.csv", index=False)

print("\nDataset saved successfully!")