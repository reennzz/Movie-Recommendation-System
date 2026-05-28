import sys
import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
APP_DIR = Path(__file__).resolve().parent
for path in (ROOT_DIR, APP_DIR):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

load_dotenv(ROOT_DIR / ".env")

from utils import fetch_poster, load_model
from src.recommend import recommend

st.set_page_config(page_title="Movie Recommendation System", layout="centered")
st.title("Movie Recommendation System")

#load model
matrix, similarity = load_model()
movie_list = list(matrix.columns)

selected_movie = st.selectbox(
    "Select a movie",
    movie_list
)

def get_movie_api_key():
    try:
        return st.secrets["OMDB_API_KEY"]
    except Exception:
        return os.getenv("OMDB_API_KEY") or os.getenv("TMDB_API_KEY", "")

@st.cache_data(show_spinner=False)
def get_poster(movie_title, api_key):
    return fetch_poster(movie_title, api_key)

if st.button("Recommend"):
    results = recommend(selected_movie, matrix, similarity)
    movie_api_key = get_movie_api_key()
    
    st.subheader("Recommended Movies: ")
    columns = st.columns(len(results))
    for column, movie in zip(columns, results):
        with column:
            st.image(get_poster(movie, movie_api_key), use_column_width=True)
            st.caption(movie)
