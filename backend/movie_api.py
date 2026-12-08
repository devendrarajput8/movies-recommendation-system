
import os
import requests
from pathlib import Path
from dotenv import load_dotenv
from functools import lru_cache


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("TMDB_API_KEY")

BASE_URL = "https://api.themoviedb.org/3"
IMAGE_URL = "https://image.tmdb.org/t/p/w500"


@lru_cache(maxsize=512)
def fetch_movie_details(title):

    if not API_KEY:
        raise RuntimeError("TMDB API key is missing")

    url = f"{BASE_URL}/search/movie"

    params = {
        "api_key": API_KEY,
        "query": title
    }

    response = requests.get(
        url,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    results = response.json().get("results", [])

    if not results:
        return None

    movie = results[0]
    poster_path = movie.get("poster_path")

    return {
        "title": movie.get("title"),
        "poster": (
            IMAGE_URL + poster_path
            if poster_path else None
        ),
        "rating": movie.get("vote_average"),
        "overview": movie.get("overview")
    }


# Independent API testing
if __name__ == "__main__":

    movie = input("Enter movie name: ")
    print(fetch_movie_details(movie))
