import pandas as pd
import streamlit as st

# MUST be first
st.set_page_config(page_title="Movie Dashboard", layout="wide")

st.title(" TMDB Movie Dashboard")

# Load data
df = pd.read_csv("data/movies.csv")

#  Search
search = st.text_input("Search movie")

if search:
    df = df[df["title"].str.contains(search, case=False)]

# Sidebar filter
st.sidebar.header("Filter")
min_rating = st.sidebar.slider("Minimum Rating", 0.0, 10.0, 5.0)

filtered_df = df[df["vote_average"] >= min_rating]

# Display table
st.subheader("Movies Data")
st.dataframe(filtered_df)

# Charts
st.subheader("Top 10 Popular Movies")
top_movies = filtered_df.sort_values(by="popularity", ascending=False).head(10)

st.bar_chart(top_movies.set_index("title")["popularity"])

# Stats
st.subheader("Statistics")
col1, col2 = st.columns(2)

with col1:
    st.metric("Average Rating", round(filtered_df["vote_average"].mean(), 2))

with col2:
    st.metric("Max Popularity", round(filtered_df["popularity"].max(), 2))