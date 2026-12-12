import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import py7zr
import os

st.set_page_config(
    page_title="Zomato Restaurant Analytics",   
    page_icon="🍽️",
    layout="wide"
)

@st.cache_data
def load_data():
    archive_name = "dataset/zomato_sample(2).7z"
    with py7zr.SevenZipFile(archive_name, mode="r") as archive:
        csv_filename = archive.getnames()[0]
        if not os.path.exists(csv_filename):
            archive.extractall()
    return pd.read_csv(csv_filename)

df = load_data()




st.sidebar.title("🔎 Dashboard Filters")
st.sidebar.caption("Customize your restaurant analysis")
st.sidebar.divider()
st.sidebar.subheader("📍 Location & Restaurant")

locations = ['All'] + sorted(df['location'].dropna().unique().tolist())

selected_location = st.sidebar.selectbox(
    "Select Location",
    locations
)

if selected_location != 'All':
    df = df[df['location'] == selected_location]


restaurant_types = ['All'] + sorted(
    df['listed_in(type)'].dropna().unique().tolist()
)

selected_type = st.sidebar.selectbox(
    "Select Restaurant Type",
    restaurant_types
)

if selected_type != 'All':
    df = df[df['listed_in(type)'] == selected_type]

online_options = ['All'] + sorted(
    df['online_order'].dropna().unique().tolist()
)

selected_online = st.sidebar.selectbox(
    "Online Order Availability",
    online_options
)

if selected_online != 'All':
    df = df[df['online_order'] == selected_online]


st.sidebar.divider()
st.sidebar.subheader("⭐ Rating & Budget")
min_rating = st.sidebar.slider(
    "Minimum Restaurant Rating",
    min_value=0.0,
    max_value=5.0,
    value=0.0,
    step=0.5
)
if min_rating > 0:
    df = df[df['rate'] >= min_rating]

min_cost, max_cost = st.sidebar.slider(
    "Select Cost Range (₹)",
    min_value=40,
    max_value=6000,
    value=(40, 6000),
    step=100
)

if min_cost > 40 or max_cost < 6000:
    df = df[
        (df['approx_cost(for two people)'] >= min_cost) &
        (df['approx_cost(for two people)'] <= max_cost)
    ]

# Table Booking Filter

booking_options = ['All'] + sorted(
    df['book_table'].dropna().unique().tolist()
)

selected_booking = st.sidebar.selectbox(
    "Table Booking Availability",
    booking_options
)

if selected_booking != 'All':
    df = df[df['book_table'] == selected_booking]


st.title("🍽️ Zomato Restaurant Analytics")

st.markdown(
    "Explore restaurant ratings, pricing, cuisines and customer preferences across Bangalore."
)

st.caption("📍 Location: Bangalore | 📊 Data Analysis Project")

st.divider()

st.success("Dataset Loaded Successfully!")

st.subheader("📊 Key Performance Indicators")
st.caption("A quick overview of restaurant performance and customer engagement")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Listings",
        value=f"{len(df):,}"
    )

with col2:
    st.metric(
        label="Average Rating",
        value=round(df['rate'].mean(), 2),
        help="Average customer rating across selected restaurants"
    )

with col3:
    st.metric(
        label="Average Cost for Two",
        value=f"₹{df['approx_cost(for two people)'].mean():,.0f}",
        help="Average estimated restaurant cost for two people"
    )

with col4:
    st.metric(
        label="Total Votes",
        value=f"{df['votes'].sum():,}",
        help="Total customer votes received by all selected restaurants"
    )

st.divider()
st.subheader("🍽️ Restaurant Type Distribution")

col1, col2 = st.columns(2)

with col1:

    restaurant_types = df['listed_in(type)'].value_counts()

    fig, ax = plt.subplots(figsize=(7, 5))

    restaurant_types.plot(
        kind='bar',
        ax=ax,
        color='#E23744',
        edgecolor='black'
    )

    ax.set_title("Restaurant Type Distribution", fontsize=14, fontweight='bold')
    ax.set_xlabel("Restaurant Type")
    ax.set_ylabel("Number of Listings")
    ax.tick_params(axis='x', rotation=35)

    fig.tight_layout()

    st.pyplot(fig, use_container_width=True)

with col2:

    top_locations = df['location'].value_counts().head(10)

    fig, ax = plt.subplots(figsize=(7, 5))

    top_locations.plot(
        kind='barh',
        ax=ax,
        color='#F4A261',
        edgecolor='black'
    )

    ax.set_title(
        "Top 10 Restaurant Locations",
        fontsize=14,
        fontweight='bold'
    )

    ax.set_xlabel("Number of Listings")
    ax.set_ylabel("Location")

    ax.invert_yaxis()

    fig.tight_layout()

    st.pyplot(fig, use_container_width=True)

   

st.divider()
st.subheader("⭐ Restaurant Rating Analysis")

col1, col2 = st.columns(2)

with col1:

    ratings = df['rate'].dropna()

    fig, ax = plt.subplots(figsize=(7, 5))

    ax.hist(
        ratings,
        bins=10,
        color='#E23744',
        edgecolor='white'
    )

    ax.set_title(
        "Distribution of Restaurant Ratings",
        fontsize=14,
        fontweight='bold'
    )

    ax.set_xlabel("Restaurant Rating")
    ax.set_ylabel("Number of Listings")

    fig.tight_layout()

    st.pyplot(fig, use_container_width=True)

with col2:

    online_orders = df['online_order'].value_counts()

    fig, ax = plt.subplots(figsize=(4,2))

    ax.pie(
        online_orders,
        labels=online_orders.index,
        autopct='%1.1f%%',
        startangle=90,
        colors=['#E23744', '#F4A261'],
        wedgeprops={'edgecolor': 'white'}
    )

    ax.set_title(
        "Online Order Availability",
        fontsize=6,
        fontweight='bold'
    )

    fig.tight_layout()

    st.pyplot(fig, use_container_width=True)


st.divider()
st.subheader("🪑 Table Booking Availability")

col1, col2 = st.columns(2)

with col1:

    table_booking = df['book_table'].value_counts()

    fig, ax = plt.subplots(figsize=(3,2))

    ax.pie(
        table_booking,
        labels=table_booking.index,
        autopct='%1.1f%%',
        startangle=90,
        colors=['#E23744', '#F4A261'],
        wedgeprops={
            'edgecolor': 'white',
            'linewidth': 2
        }
    )

    ax.set_title(
        "Table Booking Availability",
        fontsize=6,
        fontweight='bold'
    )

    fig.tight_layout()

    st.pyplot(fig, width="stretch")

with col2:
    online_rating = df.groupby('online_order')['rate'].mean()

    fig, ax = plt.subplots(figsize=(9,9))

    online_rating.plot(
        kind='bar',
        ax=ax,
        color=['#F4A261', '#E23744'],
        edgecolor='black'
    )

    ax.set_title(
        "Average Rating by Online Order",
        fontsize=14,
        fontweight='bold'
    )
    ax.set_xlabel("Online Order")
    ax.set_ylabel("Average Rating")
    ax.set_ylim(0, 5)
    ax.tick_params(axis='x', rotation=0)

    fig.tight_layout()
    st.pyplot(fig, width="stretch")


st.divider()
st.subheader("📍 Average Rating by Location")

col1, col2 = st.columns(2)

with col1:
    location_rating = (
        df.groupby('location')['rate']
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(7, 5))

    location_rating.plot(
        kind='barh',
        ax=ax,
        color='#E23744',
        edgecolor='black'
    )

    ax.set_title("Top 10 Highest Rated Locations")
    ax.set_xlabel("Average Rating")
    ax.set_ylabel("Location")
    ax.invert_yaxis()

    fig.tight_layout()
    st.pyplot(fig, width="stretch")

with col2:
    top_cuisines = df['cuisines'].value_counts().head(10)

    fig, ax = plt.subplots(figsize=(7, 5))

    top_cuisines.plot(
        kind='barh',
        ax=ax,
        color='#F4A261',
        edgecolor='black'
    )

    ax.set_title("Top 10 Popular Cuisines")
    ax.set_xlabel("Number of Restaurants")
    ax.set_ylabel("Cuisine")
    ax.invert_yaxis()

    fig.tight_layout()
    st.pyplot(fig, width="stretch")


st.divider()
st.subheader("💰 Restaurant Cost Analysis")

col1, col2 = st.columns(2)

with col1:
    cost_data = df['approx_cost(for two people)'].dropna()

    fig, ax = plt.subplots(figsize=(7, 5))

    ax.hist(
        cost_data,
        bins=30,
        color='#E23744',
        edgecolor='white'
    )

    ax.set_title("Restaurant Cost Distribution")
    ax.set_xlabel("Approximate Cost for Two (₹)")
    ax.set_ylabel("Number of Restaurants")

    fig.tight_layout()
    st.pyplot(fig, width="stretch")

with col2:
    cost_rating = (
        df.groupby('approx_cost(for two people)')['rate']
        .mean()
        .sort_index()
    )

    fig, ax = plt.subplots(figsize=(7, 5))

    cost_rating.plot(
        kind='line',
        ax=ax,
        color='#E23744',
        marker='o'
    )

    ax.set_title("Average Rating by Restaurant Cost")
    ax.set_xlabel("Cost for Two (₹)")
    ax.set_ylabel("Average Rating")
    ax.set_ylim(0, 5)

    fig.tight_layout()
    st.pyplot(fig, width="stretch")

st.divider()
st.subheader("📋 Restaurant Data Preview")

st.caption(f"Showing {len(df):,} restaurants based on selected filters")

st.dataframe(
    df[
        ['name', 'location', 'rate', 'votes',
         'approx_cost(for two people)', 'cuisines']
    ],
    width="stretch",
    hide_index=True
)
