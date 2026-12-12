import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("All libraries imported successfully!")

df=pd.read_csv("dataset/zomato.csv")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nMissing Value Percentage:")
print((df.isnull().sum()/len(df))*100)

print("\nStatistical Summary:")
print(df.describe())

print("\nComplete Dataset Summary:")
print(df.describe(include='all'))

missing_values=df.isnull().sum()
print("\nColumns with Missing Values:")
print(missing_values[missing_values > 0])

categorical_columns=df.select_dtypes(include='object').columns
for col in categorical_columns:
    print(f"Column: {col}")
    print("unique values:",df[col].nunique)

duplicates=df[df.duplicated()]
print("\nDuplicate Records:")
print(duplicates.head(5))
print("\nTotal Duplicates:",len(duplicates))

print("\nColumn Data Types:")
print(df.dtypes)

print("\nUnique Rating Values:")
print(df['rate'].unique()[:30])

print("\nNEW Ratings:")
print((df['rate'] == 'NEW').sum())

print("\nMissing Ratings:")
print(df['rate'].isnull().sum())

print("\nTotal Restaurants:", len(df))
print("\nRating Value Counts:")
print(df['rate'].value_counts(dropna=False).head(10))

print("\nRating Column Data Type:")
print(df['rate'].dtype)


df['rate'] = df['rate'].str.replace('/5', '', regex=False).str.strip()

print("\nCleaned Rating Values:")
print(df['rate'].unique()[:30])

print("\nDash Ratings:")
print((df['rate'] == '-').sum())


df['rate'] = df['rate'].replace(['NEW', '-'], np.nan)
print("\nRating Value Counts After Replacement:")
print(df['rate'].value_counts(dropna=False).head(10))

df['rate'] = pd.to_numeric(df['rate'])
print("\nRating Data Type After Conversion:")
print(df['rate'].dtype)

print("\nRating Column Information:")
print(df['rate'].dtype)

print("\nRating Statistical Summary:")
print(df['rate'].describe())

df.to_csv("dataset/zomato_cleaned.csv", index=False)