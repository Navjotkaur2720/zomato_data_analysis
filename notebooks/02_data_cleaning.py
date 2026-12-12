import pandas as pd
import numpy as np

df = pd.read_csv("dataset/zomato_cleaned.csv")
print("Cleaned Dataset Loaded Successfully!")

print("\nDataset Shape:")
print(df.shape)

print("\nRating Data Type:")
print(df['rate'].dtype)

print("\nCost Column Data Type:")
print(df['approx_cost(for two people)'].dtype)

print("\nUnique Cost Values:")
print(df['approx_cost(for two people)'].unique()[:30])

print("\nMissing Cost Values:")
print(df['approx_cost(for two people)'].isnull().sum())

if df['approx_cost(for two people)'].dtype == 'object':
    df['approx_cost(for two people)'] = (
        df['approx_cost(for two people)']
        .str.replace(',', '', regex=False)
    )
    df['approx_cost(for two people)'] = pd.to_numeric(
        df['approx_cost(for two people)']
    )

print("\nCost Data Type After Cleaning:")
print(df['approx_cost(for two people)'].dtype)

print("\nCost Statistical Summary:")
print(df['approx_cost(for two people)'].describe())

df.to_csv("dataset/zomato_cleaned.csv", index=False)

print("\nUpdated cleaned dataset saved successfully!")

print("\nOnline Order Value Counts:")
print(df['online_order'].value_counts(dropna=False))

print("\nUnique Values:")
print(df['online_order'].unique())

print("\nData Type:")
print(df['online_order'].dtype)

print("\nBook Table Value Counts:")
print(df['book_table'].value_counts(dropna=False))

print("\nUnique Values:")
print(df['book_table'].unique())

print("\nData Type:")
print(df['book_table'].dtype)

print("\nVotes Data Type:")
print(df['votes'].dtype)

print("\nMissing Votes:")
print(df['votes'].isnull().sum())

print("\nVotes Statistical Summary:")
print(df['votes'].describe())

print("\nRestaurant Type Data Type:")
print(df['rest_type'].dtype)

print("\nMissing Restaurant Types:")
print(df['rest_type'].isnull().sum())

print("\nTop 20 Restaurant Types:")
print(df['rest_type'].value_counts().head(20))

print("\nUnique Restaurant Types:")
print(df['rest_type'].nunique())

df['rest_type'] = df['rest_type'].fillna('Unknown')

print("\nMissing Values After Cleaning:")
print(df['rest_type'].isnull().sum())

df.to_csv("dataset/zomato_cleaned_2.csv", index=False)
print("Updated dataset saved successfully!")