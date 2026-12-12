import pandas as pd
import numpy as np

df = pd.read_csv("dataset/zomato_final_cleaned.csv")

print("Zomato Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)

print("\nFirst 5 Records:")
print(df.head())

print("\nStatistical Summary:")
print(df.describe())

print("\nRestaurant Type Distribution:")
print(df['listed_in(type)'].value_counts())

print("\nTop 10 Restaurant Locations:")
print(df['location'].value_counts().head(10))

print("\nTop 10 Cuisines:")
print(df['cuisines'].value_counts().head(10))

print("\nTop 10 Highest Rated Restaurants:")

top_rated = df.sort_values(
    by='rate',
    ascending=False
)

print(top_rated[['name', 'location', 'rate', 'votes']].head(10))

print("\nTop 10 Most Expensive Restaurants:")

expensive = df.sort_values(
    by='approx_cost(for two people)',
    ascending=False
)

print(
    expensive[['name', 'location', 'approx_cost(for two people)', 'rate']]
    .head(10)
)

print("\nOnline Order Distribution:")
print(df['online_order'].value_counts())

print("\nTable Booking Distribution:")
print(df['book_table'].value_counts())

print("\nAverage Rating Based on Online Order:")
online_rating = df.groupby('online_order')['rate'].mean()
print(online_rating)

print("\nAverage Rating by Location:")

location_rating = (
    df.groupby('location')['rate']
    .mean()
    .sort_values(ascending=False)
)

print(location_rating.head(10))

print("\nAverage Rating by Restaurant Cost:")

cost_rating = df.groupby(
    'approx_cost(for two people)'
)['rate'].mean()

print(cost_rating.sort_index(ascending=False).head(10))