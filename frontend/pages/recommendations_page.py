import streamlit as st
import requests
import sys
from pathlib import Path

# -----------------------
# Path fix
# -----------------------
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from frontend.frontend_config import (
    API_BASE_URL,
    APP_TITLE,
    APP_ICON,
    PAGE_LAYOUT,
    SPOTIFY_CSS
)

# -----------------------
# Page config
# -----------------------
st.set_page_config(
    page_title=f"{APP_TITLE} – Recommendations",
    page_icon=APP_ICON,
    layout=PAGE_LAYOUT
)

# Apply global CSS
st.markdown(SPOTIFY_CSS, unsafe_allow_html=True)

# -----------------------
# API HELPERS (MATCH BACKEND)
# -----------------------
def start_rating_session():
    try:
        r = requests.get(f"{API_BASE_URL}/start-rating-session", timeout=10)
        return r.status_code == 200, r.json()
    except Exception as e:
        return False, str(e)

def submit_ratings_and_recommend(ratings):
    try:
        r = requests.post(
            f"{API_BASE_URL}/submit-ratings-and-recommend",
            json={"ratings": ratings},
            timeout=20
        )
        return r.status_code == 200, r.json()
    except Exception as e:
        return False, str(e)

# -----------------------
# SIDEBAR
# -----------------------
with st.sidebar:
    st.markdown("<h1>🎶 Rhythmia</h1>", unsafe_allow_html=True)
    st.markdown("<p>Discover music that feels right.</p>", unsafe_allow_html=True)
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("**How it works**")
    st.markdown("- Rate 10 songs")
    st.markdown("- We learn your taste")
    st.markdown("- Get personal recommendations")

# -----------------------
# HERO
# -----------------------
st.markdown("""
<div class="postcard postcard-accent fade-in">
    <h1 class="text-gradient">Music Recommendations</h1>
    <p class="postcard-subtitle">
        Rate a few tracks and let Rhythmia do the rest.
    </p>
</div>
""", unsafe_allow_html=True)

# -----------------------
# STEP 1: LOAD SONGS
# -----------------------
if "rating_songs" not in st.session_state:
    ok, data = start_rating_session()
    if not ok:
        st.error("❌ Could not start rating session")
        st.stop()

    st.session_state["rating_songs"] = data["songs"]
    st.session_state["ratings"] = {}

songs = st.session_state["rating_songs"]

st.markdown("""
<div class="postcard postcard-soft fade-in">
    <h2 class="postcard-title">🎧 Rate These Songs</h2>
    <p class="postcard-subtitle">
        Rate each song from 1 to 5 stars.
    </p>
</div>
""", unsafe_allow_html=True)

# -----------------------
# SONG CARDS + SLIDERS
# -----------------------
for song in songs:
    st.markdown(
        f"""
        <div class="postcard fade-in">
            <h3>{song['track_name']}</h3>
            <small>{song['artists']} • {song['track_genre']}</small>
        </div>
        """,
        unsafe_allow_html=True
    )

    rating = st.slider(
        f"Rating: {song['track_name']}",
        1, 5, 3,
        key=f"rating_{song['id']}"
    )

    st.session_state["ratings"][song["id"]] = {
        "df_index": song["df_index"],
        "rating": rating
    }

st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)

# -----------------------
# STEP 2: SUBMIT RATINGS
# -----------------------
if st.button("✨ Get My Recommendations"):
    with st.spinner("Analyzing your taste..."):
        ratings_payload = list(st.session_state["ratings"].values())
        ok, response = submit_ratings_and_recommend(ratings_payload)

    if not ok:
        st.error(response)
        st.stop()

    st.session_state["recommendations"] = response["recommendations"]

# -----------------------
# STEP 3: SHOW RECOMMENDATIONS
# -----------------------
if "recommendations" in st.session_state:
    st.markdown("""
    <div class="postcard postcard-highlight fade-in">
        <h2 class="postcard-title">🎯 Your Recommendations</h2>
        <p class="postcard-subtitle">
            Based on your ratings.
        </p>
    </div>
    """, unsafe_allow_html=True)

    for rec in st.session_state["recommendations"]:
        st.markdown(
            f"""
            <div class="postcard fade-in">
                <h3>{rec['track_name']}</h3>
                <small>{rec['artists']} • {rec['track_genre']}</small>
            </div>
            """,
            unsafe_allow_html=True
        )

# -----------------------
# FOOTER
# -----------------------
st.markdown("""
<div class="postcard postcard-soft fade-in" style="text-align:center;">
    <p>
        Taste is personal. Rhythmia listens.<br>
        <small>Rhythmia Wrapped</small>
    </p>
</div>
""", unsafe_allow_html=True)
