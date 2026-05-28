import pickle
import re
from urllib.parse import quote, urlencode
from urllib.request import urlopen
import json

def load_model():
    matrix = pickle.load(open("models/matrix.pkl", "rb"))
    similarity = pickle.load(open("models/similarity.pkl", "rb"))
    return matrix, similarity

def split_title_year(movie_title):
    match = re.search(r"\((\d{4})\)$", movie_title)
    year = match.group(1) if match else None
    title = re.sub(r"\s*\(\d{4}\)$", "", movie_title).strip()
    title = fix_article_title(title)
    return title, year

def fix_article_title(title):
    for article in ("The", "A", "An"):
        suffix = ", " + article
        if title.endswith(suffix):
            return article + " " + title[:-len(suffix)]
    return title

def placeholder_poster(movie_title):
    title, _ = split_title_year(movie_title)
    return "https://dummyimage.com/300x450/222831/eeeeee.png&text=" + quote(title)

def fetch_poster(movie_title, api_key):
    if not api_key:
        return placeholder_poster(movie_title)

    title, year = split_title_year(movie_title)
    params = {
        "apikey": api_key,
        "t": title,
        "type": "movie",
    }
    if year:
        params["y"] = year

    url = "https://www.omdbapi.com/?" + urlencode(params)

    try:
        with urlopen(url, timeout=5) as response:
            data = json.loads(response.read().decode("utf-8"))
    except Exception:
        return placeholder_poster(movie_title)

    poster = data.get("Poster")
    if not poster or poster == "N/A":
        return placeholder_poster(movie_title)

    return poster
