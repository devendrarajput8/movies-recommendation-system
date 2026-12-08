
from fastapi import FastAPI, HTTPException, Query
from backend.recommender import recommend, get_movies
from backend.movie_api import fetch_movie_details
from concurrent.futures import ThreadPoolExecutor
import requests
import logging
import time


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="CineMatch AI",
    version="2.0.0"
)


@app.get("/")
def home():
    return {"message": "CineMatch AI API is running successfully"}


@app.get("/movies")
def movies():
    return {"movies": get_movies()}


def get_movie_details(movie):

    try:
        details = fetch_movie_details(movie)

    except (requests.RequestException, RuntimeError) as error:
        logger.warning(
            "TMDB failed for %s: %s",
            movie,
            type(error).__name__
        )
        details = None

    return {
        "title": movie,
        "poster": details.get("poster") if details else None,
        "rating": details.get("rating") if details else None,
        "overview": details.get("overview") if details else None
    }


@app.get("/recommend")
def recommend_movies(
    title: str,
    n: int = Query(5, ge=1, le=20)
):

    start = time.perf_counter()

    recommendations = recommend(title, n)

    if recommendations == ["Movie not found"]:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    with ThreadPoolExecutor(max_workers=5) as executor:
        results = list(
            executor.map(get_movie_details, recommendations)
        )

    logger.info(
        "Recommendations completed in %.2f seconds",
        time.perf_counter() - start
    )

    return {
        "selected_movie": title,
        "recommendations": results
    }
