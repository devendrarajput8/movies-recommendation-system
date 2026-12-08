
import os
from html import escape
from urllib.parse import urlparse

import requests
import streamlit as st


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="CineMatch AI",
    page_icon="🎬",
    layout="wide"
)


# ==========================================
# HTML RENDERING FUNCTION
# ==========================================

def render_html(content):
    clean_html = "\n".join(
        line.strip()
        for line in content.splitlines()
        if line.strip()
    )

    st.markdown(
        clean_html,
        unsafe_allow_html=True
    )


# ==========================================
# BACKEND CONFIGURATION
# ==========================================

backend_url = os.getenv("BACKEND_URL")

if not backend_url:
    try:
        backend_url = st.secrets.get("BACKEND_URL")
    except FileNotFoundError:
        backend_url = None

API_URL = (
    backend_url or "http://127.0.0.1:8000"
).strip().rstrip("/")


# ==========================================
# CUSTOM CSS AND ANIMATIONS
# ==========================================

render_html("""
<style>

:root {
    color-scheme: dark;
}

.stApp {
    background: linear-gradient(
        125deg,
        #08090e,
        #210b17,
        #10121e,
        #08090e
    );
    background-size: 300% 300%;
    animation: ambient 22s ease infinite;
    color: #f5f5f7;
}

@keyframes ambient {
    0%, 100% {
        background-position: 0% 50%;
    }

    50% {
        background-position: 100% 50%;
    }
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stAppViewContainer"] .block-container {
    max-width: 1440px;
    padding-top: 4rem;
    padding-bottom: 3rem;
}

.stApp h1,
.stApp h2,
.stApp h3,
.stApp p,
.stApp label {
    color: #f5f5f7;
}


/* BRAND */

.brand {
    font-size: 1.85rem;
    font-weight: 900;
    letter-spacing: -1px;
    color: #ff4054;
    margin: 0 0 12px;
}

.brand span {
    color: #ffffff;
}


/* NAVIGATION */

[data-testid="stRadio"] [role="radiogroup"] {
    gap: 1rem;
    flex-wrap: wrap;
}

[data-testid="stRadio"] label {
    padding: 8px 15px;
    border-radius: 9px;
    transition: background .2s, transform .2s;
}

[data-testid="stRadio"] label:hover {
    background: #ffffff18;
    transform: translateY(-2px);
}


/* HERO SECTION */

.hero {
    padding: clamp(28px, 6vw, 85px)
             clamp(22px, 5vw, 70px);

    border: 1px solid #ffffff15;
    border-radius: 24px;

    background:
        radial-gradient(
            ellipse at 90% 15%,
            #a8173855,
            transparent 60%
        ),
        linear-gradient(110deg, #11121e, #260e1b);

    margin: 16px 0 24px;
    box-shadow: 0 20px 70px #0005;
}

.eyebrow {
    color: #ff6476;
    font-size: .76rem;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero h1 {
    font-size: clamp(2.2rem, 5.5vw, 4.6rem);
    line-height: 1.04;
    letter-spacing: -.055em;
    margin: 16px 0;
    max-width: 850px;
}

.hero h1 span {
    color: #ff4054;
}

.hero p {
    color: #c4bdc8;
    max-width: 650px;
    font-size: 1.05rem;
    line-height: 1.7;
}


/* SEARCH BAR */

[data-baseweb="select"] > div {
    background: #171824;
    border: 1px solid #555064;
    border-radius: 12px;
    color: #ffffff;
}

[data-baseweb="select"] > div:hover {
    border-color: #ff4054;
}

[data-baseweb="popover"] [role="listbox"] {
    background: #171824;
    color: #ffffff;
}


/* BUTTONS */

.stButton button {
    background: linear-gradient(
        110deg,
        #d91c39,
        #a90e32
    );

    color: white;
    border: 0;
    border-radius: 12px;
    min-height: 48px;
    font-weight: 750;

    transition:
        transform .2s,
        box-shadow .2s;
}

.stButton button:hover:not(:disabled) {
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 8px 30px #ed294955;
}

.stButton button:disabled {
    opacity: .45;
}


/* MOVIE GRID */

.movie-grid {
    display: grid;

    grid-template-columns:
        repeat(auto-fit, minmax(min(100%, 190px), 1fr));

    gap: 20px;
    margin: 20px 0 36px;
}

.movie-card {
    background: #14151e;
    border: 1px solid #ffffff15;
    border-radius: 15px;
    overflow: hidden;
    min-width: 0;

    transition:
        transform .25s,
        box-shadow .25s,
        border-color .25s;
}

.movie-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 15px 35px #0009;
    border-color: #ff4054;
}

.poster {
    aspect-ratio: 2 / 3;
    overflow: hidden;
    background: #252433;

    display: grid;
    place-items: center;
}

.poster img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform .4s;
}

.movie-card:hover img {
    transform: scale(1.055);
}

.poster-fallback {
    color: #bcb7c6;
    text-align: center;
    padding: 12px;
}

.movie-info {
    padding: 15px;
}

.movie-info h3 {
    font-size: 1.05rem;
    margin: 0 0 9px;
    line-height: 1.4;
    overflow-wrap: anywhere;
}

.rating {
    color: #ffd16b;
    font-size: .85rem;
    font-weight: 700;
}

.movie-info details {
    color: #c9c4cf;
    font-size: .85rem;
    line-height: 1.6;
    margin-top: 12px;
}

.movie-info summary {
    cursor: pointer;
    color: #ff8291;
}


/* LOADING ANIMATION */

.loader {
    display: flex;
    align-items: center;
    justify-content: center;

    gap: 18px;
    padding: 36px;
    color: #ffffff;
}

.reel {
    width: 44px;
    height: 44px;

    border: 4px dashed #ff4054;
    border-radius: 50%;

    animation: spin 1.3s linear infinite;
    box-shadow: 0 0 22px #ff405455;
}

@keyframes spin {
    to {
        transform: rotate(360deg);
    }
}


/* ABOUT SECTION */

.about-panel {
    background: #14151ecc;
    border: 1px solid #ffffff18;
    border-radius: 20px;

    padding: 30px;
    margin: 20px 0;
    line-height: 1.8;
}

.about-panel p {
    color: #c9c4cf;
}

.tech {
    display: inline-block;

    padding: 5px 12px;
    border: 1px solid #ffffff22;
    border-radius: 20px;

    margin: 4px;
    color: #ddd;
    font-size: .85rem;
}


/* FOOTER */

.footer {
    border-top: 1px solid #ffffff18;

    padding-top: 24px;
    margin-top: 40px;

    color: #aaa;
    font-size: .8rem;
    text-align: center;
}


/* MOBILE RESPONSIVE DESIGN */

@media (max-width: 600px) {

    .hero {
        padding: 30px 20px;
    }

    .movie-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 12px;
    }

    .movie-info {
        padding: 10px;
    }

    .movie-info h3 {
        font-size: .95rem;
    }

    .about-panel {
        padding: 20px;
    }

    .eyebrow {
        letter-spacing: 1.5px;
    }
}


/* ACCESSIBILITY */

@media (prefers-reduced-motion: reduce) {

    *, *::before, *::after {
        animation: none !important;
        transition: none !important;
    }
}

</style>
""")


# ==========================================
# LOAD MOVIE LIBRARY
# ==========================================

@st.cache_data(ttl=3600, show_spinner=False)
def load_movies(api_url):

    response = requests.get(
        f"{api_url}/movies",
        timeout=(5, 60)
    )

    response.raise_for_status()

    return response.json()["movies"]


# ==========================================
# CUSTOM LOADING ANIMATION
# ==========================================

def loader(message):

    slot = st.empty()

    slot.markdown(
        f'<div class="loader" role="status">'
        f'<div class="reel"></div>'
        f'<span>{escape(message)}</span>'
        f'</div>',
        unsafe_allow_html=True
    )

    return slot


# ==========================================
# MOVIE CARD COMPONENT
# ==========================================

def movie_card(movie):

    title = escape(
        str(movie.get("title") or "Untitled")
    )

    overview = escape(
        str(
            movie.get("overview")
            or "Description unavailable."
        )
    )

    poster = str(movie.get("poster") or "")

    parsed = urlparse(poster)

    if (
        parsed.scheme == "https"
        and parsed.hostname == "image.tmdb.org"
    ):

        visual = (
            f'<img src="{escape(poster, quote=True)}" '
            f'alt="Poster for {title}" loading="lazy">'
        )

    else:

        visual = (
            '<span class="poster-fallback">'
            '🎬<br>Poster unavailable'
            '</span>'
        )

    try:

        rating = float(movie.get("rating"))

        score = (
            f"★ {rating:.1f} / 10"
            if 0 < rating <= 10
            else "Not rated"
        )

    except (ValueError, TypeError):

        score = "Not rated"

    return (
        f'<article class="movie-card">'
        f'<div class="poster">{visual}</div>'
        f'<div class="movie-info">'
        f'<h3>{title}</h3>'
        f'<div class="rating">{score}</div>'
        f'<details>'
        f'<summary>Movie overview</summary>'
        f'<p>{overview}</p>'
        f'</details>'
        f'</div>'
        f'</article>'
    )


# ==========================================
# NAVIGATION BAR
# ==========================================

render_html("""
<div class="brand">
    CINE<span>MATCH</span> AI
</div>
""")

page = st.radio(
    "Navigation",
    ["Home", "About"],
    horizontal=True,
    label_visibility="collapsed",
    key="navigation"
)


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    render_html("""
    <section class="hero">

        <div class="eyebrow">
            Your personal cinema discovery engine
        </div>

        <h1>
            Find your next
            <span>favourite movie.</span>
        </h1>

        <p>
            One movie. A world of possibilities.
            Discover films that match your taste
            through intelligent content-based
            recommendations.
        </p>

    </section>
    """)

    loading = loader(
        "Opening the movie library..."
    )

    try:

        movies = load_movies(API_URL)

    except (requests.RequestException, ValueError, KeyError):

        loading.empty()

        st.error(
            "Movie library unavailable. "
            "The backend may be starting up. "
            "Wait a moment and retry. "
            "If the problem continues, check "
            "BACKEND_URL and backend logs."
        )

        if st.button("Retry"):
            st.rerun()

        st.stop()

    finally:

        loading.empty()

    if not movies:

        st.warning("The movie library is empty.")
        st.stop()

    st.subheader("Discover your next watch")

    left, right = st.columns([3, 1])

    with left:

        selected = st.selectbox(
            "Search the movie library",
            movies,
            index=None,
            placeholder="Search for a movie you love...",
            key="selected_movie"
        )

    with right:

        count = st.slider(
            "Number of movies",
            min_value=1,
            max_value=10,
            value=5,
            key="movie_count"
        )

    if st.button(
        "▶ Find my movies",
        disabled=not selected,
        use_container_width=True
    ):

        st.session_state.pop("results", None)
        st.session_state.pop("result_count", None)

        loading = loader(
            "Finding your cinematic matches..."
        )

        try:

            response = requests.get(
                f"{API_URL}/recommend",

                params={
                    "title": selected,
                    "n": count
                },

                timeout=(5, 120)
            )

            response.raise_for_status()

            st.session_state["results"] = response.json()
            st.session_state["result_count"] = count

        except requests.Timeout:

            st.error(
                "The server is taking longer than expected. "
                "Please try again."
            )

        except (requests.RequestException, ValueError):

            st.error(
                "Recommendations could not be loaded. "
                "Please retry or check the backend logs."
            )

        finally:

            loading.empty()

    result = st.session_state.get("results")

    if (
        result
        and result.get("selected_movie") == selected
        and st.session_state.get("result_count") == count
    ):

        st.subheader(
            f"Because you like {result['selected_movie']}"
        )

        recommendations = result.get(
            "recommendations", []
        )

        if recommendations:

            st.caption(
                f"{len(recommendations)} cinematic matches found"
            )

            cards = "".join(
                movie_card(movie)
                for movie in recommendations
            )

            render_html(
                '<div class="movie-grid">'
                + cards +
                '</div>'
            )

        else:

            st.info(
                "No matching movies were returned."
            )

    else:

        st.caption(
            "Select a movie and discover your next watch."
        )


# ==========================================
# ABOUT PAGE
# ==========================================

else:

    render_html("""
    <section class="hero">

        <div class="eyebrow">
            Behind the experience
        </div>

        <h1>
            Where cinema meets
            <span>machine learning.</span>
        </h1>

        <p>
            Discover the technology and the developer
            behind CineMatch AI.
        </p>

    </section>

    <section class="about-panel">

        <h2>About CineMatch AI</h2>

        <p>
            CineMatch AI is a content-based movie
            recommendation system that helps users
            discover similar films based on their
            selected movie. It uses TF-IDF to represent
            movie content as numerical vectors and
            cosine similarity to identify relevant
            matches. FastAPI serves the recommendations,
            while the Streamlit interface displays
            movie posters, ratings and descriptions
            retrieved from TMDB.
        </p>

        <div>
            <span class="tech">TF-IDF</span>
            <span class="tech">Cosine Similarity</span>
            <span class="tech">FastAPI</span>
            <span class="tech">Streamlit</span>
            <span class="tech">TMDB API</span>
        </div>

    </section>

    <section class="about-panel">

        <div class="eyebrow">
            Meet the developer
        </div>

        <h2>Devendra Kumar</h2>

        <p>
            <strong>
                AI/ML Developer ·
                Aspiring Machine Learning Engineer
            </strong>
        </p>

        <p>
            B.Tech student in Artificial Intelligence
            and Machine Learning at Ajay Kumar Garg
            Engineering College, Ghaziabad.
            Devendra focuses on building practical
            machine learning applications, intelligent
            recommendation systems and AI-powered
            solutions, with an interest in transforming
            data into useful real-world products.
        </p>

        <div>
            <span class="tech">Python</span>
            <span class="tech">Machine Learning</span>
            <span class="tech">Scikit-learn</span>
            <span class="tech">Pandas</span>
            <span class="tech">NumPy</span>
            <span class="tech">FastAPI</span>
            <span class="tech">Git &amp; GitHub</span>
        </div>

    </section>
    """)


# ==========================================
# FOOTER
# ==========================================

render_html("""
<div class="footer">

    CineMatch AI · Developed by Devendra Kumar

    <br>

    This product uses the TMDB API but is not
    endorsed or certified by TMDB.

</div>
""")
