import pickle

movies = pickle.load(open("movies.pkl","rb"))
similarity = pickle.load(open("similarity.pkl","rb"))

def recommend(movie):

    index = movies[movies["title"]==movie].index[0]

    distances = similarity[index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x:x[1]
    )[1:6]

    recommended_movies = []

    for movie in movie_list:
        recommended_movies.append(
            movies.iloc[movie[0]].title
        )

    return recommended_movies