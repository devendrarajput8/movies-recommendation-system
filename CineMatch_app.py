import os
from html import escape
from urllib.parse import urlparse

import requests
import streamlit as st

API_URL = os.getenv('BACKEND_URL', 'http://127.0.0.1:8000').rstrip('/')
st.set_page_config(page_title='CineMatch AI', page_icon='🎬', layout='wide')

st.markdown('''<style>
:root {color-scheme: dark;}
.stApp {background: linear-gradient(125deg,#08090e,#210b17,#10121e,#08090e); background-size:300% 300%; animation: ambient 22s ease infinite; color:#f5f5f7;}
@keyframes ambient {0%,100%{background-position:0% 50%}50%{background-position:100% 50%}}
[data-testid="stHeader"] {background:transparent;}
[data-testid="stAppViewContainer"] .block-container {max-width:1440px;padding-top:2rem;padding-bottom:3rem;}
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp label {color:#f5f5f7;}
.brand {font-size:1.65rem;font-weight:900;letter-spacing:-1px;color:#ff4054; margin:0 0 8px;}
.brand span {color:#fff;}
[data-testid="stRadio"] [role="radiogroup"] {gap:1rem;flex-wrap:wrap;}
[data-testid="stRadio"] label {padding:8px 15px;border-radius:9px;transition:background .2s,transform .2s;}
[data-testid="stRadio"] label:hover {background:#ffffff18;transform:translateY(-2px);}
.hero {padding:clamp(28px,6vw,85px) clamp(22px,5vw,70px);border:1px solid #ffffff15;border-radius:24px;background:radial-gradient(ellipse at 90% 15%,#a8173855,transparent 60%),linear-gradient(110deg,#11121e,#260e1b);margin:16px 0 24px;box-shadow:0 20px 70px #0005;}
.eyebrow {color:#ff6476;font-size:.76rem;font-weight:800;letter-spacing:3px;text-transform:uppercase;}
.hero h1 {font-size:clamp(2.2rem,5.5vw,4.6rem);line-height:1.04;letter-spacing:-.055em;margin:16px 0;max-width:850px;}
.hero h1 span {color:#ff4054;}
.hero p {color:#c4bdc8;max-width:650px;font-size:1.05rem;line-height:1.7;}
[data-baseweb="select"] > div {background:#171824;border:1px solid #555064;border-radius:12px;color:#fff;}
[data-baseweb="popover"] [role="listbox"] {background:#171824;color:#fff;}
.stButton button {background:linear-gradient(110deg,#d91c39,#a90e32);color:white;border:0;border-radius:12px;min-height:48px;font-weight:750;transition:transform .2s,box-shadow .2s;}
.stButton button:hover:not(:disabled) {color:white;transform:translateY(-2px);box-shadow:0 8px 30px #ed294955;}
.stButton button:disabled {opacity:.45;}
.movie-grid {display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:20px;margin:20px 0 36px;}
.movie-card {background:#14151e;border:1px solid #ffffff15;border-radius:15px;overflow:hidden;transition:transform .25s,box-shadow .25s,border-color .25s;min-width:0;}
.movie-card:hover {transform:translateY(-6px);box-shadow:0 15px 35px #0009;border-color:#ff4054;}
.poster {aspect-ratio:2/3;overflow:hidden;background:#252433;display:grid;place-items:center;}
.poster img {width:100%;height:100%;object-fit:cover;transition:transform .4s;}
.movie-card:hover img {transform:scale(1.055);}
.poster-fallback {color:#bcb7c6;text-align:center;padding:12px;}
.movie-info {padding:15px;}
.movie-info h3 {font-size:1.05rem;margin:0 0 9px;line-height:1.4;overflow-wrap:anywhere;}
.rating {color:#ffd16b;font-size:.85rem;font-weight:700;}
.movie-info details {color:#c9c4cf;font-size:.85rem;line-height:1.6;margin-top:12px;}
.movie-info summary {cursor:pointer;color:#ff8291;}
.loader {display:flex;align-items:center;justify-content:center;gap:18px;padding:36px;color:#fff;}
.reel {width:44px;height:44px;border:4px dashed #ff4054;border-radius:50%;animation:spin 1.3s linear infinite;box-shadow:0 0 22px #ff405455;}
@keyframes spin {to{transform:rotate(360deg)}}
.about-panel {background:#14151ecc;border:1px solid #ffffff18;border-radius:20px;padding:30px;margin:20px 0;line-height:1.8;}
.about-panel p {color:#c9c4cf;}
.tech {display:inline-block;padding:5px 12px;border:1px solid #ffffff22;border-radius:20px;margin:4px;color:#ddd;font-size:.85rem;}
.footer {border-top:1px solid #ffffff18;padding-top:24px;margin-top:40px;color:#aaa;font-size:.8rem;text-align:center;}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;}}
</style>''', unsafe_allow_html=True)

@st.cache_data(ttl=3600, show_spinner=False)
def load_movies():
    response = requests.get(f'{API_URL}/movies', timeout=(5,60))
    response.raise_for_status()
    return response.json()['movies']


def loader(message):
    slot = st.empty()
    slot.markdown(f'<div class="loader" role="status"><div class="reel"></div><span>{escape(message)}</span></div>', unsafe_allow_html=True)
    return slot


def movie_card(movie):
    title = escape(str(movie.get('title') or 'Untitled'))
    overview = escape(str(movie.get('overview') or 'Description unavailable.'))
    poster = str(movie.get('poster') or '')
    parsed = urlparse(poster)
    if parsed.scheme == 'https' and parsed.hostname == 'image.tmdb.org':
        visual = f'<img src="{escape(poster, quote=True)}" alt="Poster for {title}" loading="lazy">'
    else:
        visual = '<span class="poster-fallback">🎬<br>Poster unavailable</span>'
    try:
        rating = float(movie.get('rating'))
        score = f'★ {rating:.1f} / 10' if 0 < rating <= 10 else 'Not rated'
    except (ValueError, TypeError):
        score = 'Not rated'
    return f'<article class="movie-card"><div class="poster">{visual}</div><div class="movie-info"><h3>{title}</h3><div class="rating">{score}</div><details><summary>Movie overview</summary><p>{overview}</p></details></div></article>'

st.markdown('<div class="brand">CINE<span>MATCH</span> AI</div>', unsafe_allow_html=True)
page = st.radio('Navigation', ['Home','About'], horizontal=True, label_visibility='collapsed', key='navigation')

if page == 'Home':
    st.markdown('''<section class="hero"><div class="eyebrow">Your personal cinema discovery engine</div><h1>Find your next <span>favourite movie.</span></h1><p>One movie. A world of possibilities. Discover films that match your taste through intelligent content-based recommendations.</p></section>''', unsafe_allow_html=True)
    loading = loader('Opening the movie library…')
    try:
        movies = load_movies()
    except (requests.RequestException, ValueError, KeyError):
        loading.empty()
        st.error('Movie library unavailable. Check that the FastAPI backend is running, then retry.')
        if st.button('Retry'):
            st.rerun()
        st.stop()
    finally:
        loading.empty()
    if not movies:
        st.warning('The movie library is empty.')
        st.stop()
    st.subheader('Discover your next watch')
    left,right = st.columns([3,1])
    with left:
        selected = st.selectbox('Search the movie library', movies, index=None, placeholder='Search for a movie you love…', key='selected_movie')
    with right:
        count = st.slider('Number of movies',1,10,5,key='movie_count')
    if st.button('▶  Find my movies', disabled=not selected, use_container_width=True):
        st.session_state.pop('results',None)
        loading = loader('Finding your cinematic matches…')
        try:
            response = requests.get(f'{API_URL}/recommend',params={'title':selected,'n':count},timeout=(5,120))
            response.raise_for_status()
            st.session_state['results'] = response.json()
        except (requests.RequestException, ValueError):
            st.error('Recommendations could not be loaded. Please retry or check the backend terminal.')
        finally:
            loading.empty()
    result = st.session_state.get('results')
    if result and result.get('selected_movie') == selected:
        st.subheader(f"Because you like {result['selected_movie']}")
        recommendations = result.get('recommendations',[])
        if recommendations:
            st.markdown('<div class="movie-grid">'+''.join(movie_card(m) for m in recommendations)+'</div>',unsafe_allow_html=True)
        else:
            st.info('No matching movies were returned.')
    elif not result or result.get('selected_movie') != selected:
        st.caption('Select a movie and discover your next watch.')
else:
    st.markdown('''<section class="hero"><div class="eyebrow">Behind the experience</div><h1>Where cinema meets <span>machine learning.</span></h1><p>Discover the technology and the developer behind CineMatch AI.</p></section>
    <section class="about-panel"><h2>About CineMatch AI</h2><p>CineMatch AI is a content-based movie recommendation system that helps users discover similar films based on their selected movie. It uses TF-IDF to represent movie content as numerical vectors and cosine similarity to identify relevant matches. FastAPI serves the recommendations, while the Streamlit interface displays movie posters, ratings and descriptions retrieved from TMDB.</p><div><span class="tech">TF-IDF</span><span class="tech">Cosine Similarity</span><span class="tech">FastAPI</span><span class="tech">Streamlit</span><span class="tech">TMDB API</span></div></section>
    <section class="about-panel"><div class="eyebrow">Meet the developer</div><h2>Devendra Kumar</h2><p><strong>AI/ML Developer · Aspiring Machine Learning Engineer</strong></p><p>B.Tech student in Artificial Intelligence and Machine Learning at Ajay Kumar Garg Engineering College, Ghaziabad. Devendra focuses on building practical machine learning applications, intelligent recommendation systems and AI-powered solutions, with an interest in transforming data into useful real-world products.</p><div><span class="tech">Python</span><span class="tech">Machine Learning</span><span class="tech">Scikit-learn</span><span class="tech">Pandas</span><span class="tech">NumPy</span><span class="tech">FastAPI</span><span class="tech">Git &amp; GitHub</span></div></section>''',unsafe_allow_html=True)

st.markdown('<div class="footer">CineMatch AI · Developed by Devendra Kumar<br>This product uses the TMDB API but is not endorsed or certified by TMDB.</div>',unsafe_allow_html=True)
