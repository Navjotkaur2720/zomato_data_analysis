import pandas as pd
import numpy as np

df = pd.read_csv("dataset/zomato_cleaned_6.csv")

print("Latest Cleaned Dataset Loaded!")
print(df.shape)
print("\nReviews Data Type:")
print(df['reviews_list'].dtype)

print("\nMissing Reviews:")
print(df['reviews_list'].isnull().sum())

print("\nSample Reviews:")
print(df['reviews_list'].head(5))

print("\nUnique Reviews Count:")
print(df['reviews_list'].nunique())

print("\nMenu Item Data Type:")
print(df['menu_item'].dtype)

print("\nMissing Menu Items:")
print(df['menu_item'].isnull().sum())

print("\nSample Menu Items:")
print(df['menu_item'].head(10))

print("\nUnique Menu Items Count:")
print(df['menu_item'].nunique())

print("\nEmpty Menu Item Records:")
print((df['menu_item'] == '[]').sum())

df['menu_item'] = df['menu_item'].replace('[]', 'Unknown')

print("\nEmpty Menu Records After Cleaning:")
print((df['menu_item'] == '[]').sum())

df.to_csv("dataset/zomato_cleaned_7.csv", index=False)
print("Dataset saved successfully!")