import pandas as pd
from configs.config import DATA_PATH, MIN_RATINGS

def load_dataset():
    movies = pd.read_csv(DATA_PATH + "movies.csv", usecols=["movieId", "title"])
    ratings = pd.read_csv(DATA_PATH + "ratings.csv", usecols=["userId", "movieId", "rating"])
    return movies, ratings

def preprocess():
    movies, ratings = load_dataset()

    popular_movies = ratings["movieId"].value_counts()
    popular_movies = popular_movies[popular_movies >= MIN_RATINGS].index
    ratings = ratings[ratings["movieId"].isin(popular_movies)]

    active_users = ratings["userId"].value_counts()
    active_users = active_users[active_users >= MIN_RATINGS].index
    ratings = ratings[ratings["userId"].isin(active_users)]

    return ratings.merge(movies, on="movieId")
