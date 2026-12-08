
import pickle
import pandas as pd
from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity


# 1. Models folder path
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"


# 2. Load pickle files
df = pd.read_pickle(MODEL_DIR / "df.pkl")

with open(MODEL_DIR / "indices.pkl", "rb") as file:
    indices = pickle.load(file)

with open(MODEL_DIR / "tfidf_matrix.pkl", "rb") as file:
    tfidf_matrix = pickle.load(file)


# 3. Validate model data
if len(df) != tfidf_matrix.shape[0]:
    raise ValueError("Dataset and TF-IDF matrix size mismatch")


# 4. Recommendation function
def recommend(title, n=10):

    if title not in indices:
        return ["Movie not found"]

    idx = indices[title]

    # Handle movies with duplicate titles
    if isinstance(idx, pd.Series):
        idx = idx.iloc[0]

    sim_score = cosine_similarity(
        tfidf_matrix[idx],
        tfidf_matrix
    ).flatten()

    sim_idx = sim_score.argsort()[::-1]
    sim_idx = sim_idx[sim_idx != idx][:n]

    return df["title"].iloc[sim_idx].tolist()

MOVIE_TITLES = (
    df["title"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)

def get_movies():
    return MOVIE_TITLES


# 6. Test recommendation system
if __name__ == "__main__":

    print("Model loaded successfully!")
    print("Total movies:", len(df))
    print("Matrix shape:", tfidf_matrix.shape)

    movie = input("Enter movie name: ")

    recommendations = recommend(movie)

    print("\nRecommended Movies:\n")

    for i, name in enumerate(recommendations, 1):
        print(f"{i}. {name}")
