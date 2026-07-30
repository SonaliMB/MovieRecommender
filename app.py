import streamlit as st

from recommender import recommend
import pickle

movies = pickle.load(open("movies.pkl","rb"))

movie = st.selectbox(
    "Choose Movie",
    movies["title"].values
)

if st.button("Recommend"):
    recommendations = recommend(movie)
    for m in recommendations:
        st.write(m)