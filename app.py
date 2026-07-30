import streamlit as st

import recommender
import pickle

movies = pickle.load(open("movies.pkl","rb"))

movie = st.selectbox(
    "Choose Movie",
    movies["title"].values
)

if st.button("Recommend"):
    recommendations = recommender.recommend(movie)
    for m in recommendations:
        st.write(m)