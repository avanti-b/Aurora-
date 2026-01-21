import streamlit as st
import requests
import sys
from pathlib import Path
import pandas as pd

# -----------------------
# Fix import path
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
# Page configuration
# -----------------------
st.set_page_config(
    page_title=f"{APP_TITLE} – Wrapped",
    page_icon=APP_ICON,
    layout=PAGE_LAYOUT
)

# 🔥 IMPORTANT: Apply global CSS for THIS page
st.markdown(SPOTIFY_CSS, unsafe_allow_html=True)

# -----------------------
# API helpers
# -----------------------
def get_mood_distribution():
    try:
        r = requests.get(f"{API_BASE_URL}/mood-distribution", timeout=10)
        return r.status_code == 200, r.json()
    except Exception as e:
        return False, str(e)

def get_stats():
    try:
        r = requests.get(f"{API_BASE_URL}/stats", timeout=10)
        return r.status_code == 200, r.json()
    except Exception as e:
        return False, str(e)

def get_top_artists():
    try:
        r = requests.get(f"{API_BASE_URL}/top-artists?n=10", timeout=10)
        return r.status_code == 200, r.json()
    except Exception as e:
        return False, str(e)

# -----------------------
# Sidebar (matches theme)
# -----------------------
with st.sidebar:
    st.markdown("<h1>🎶 Rhythmia</h1>", unsafe_allow_html=True)
    st.markdown(
        "<p>Your personal music yearbook.</p>",
        unsafe_allow_html=True
    )
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("**Wrapped Insights**")
    st.markdown("- Mood analysis")
    st.markdown("- Listening patterns")
    st.markdown("- Top artists")

# -----------------------
# HERO CARD
# -----------------------
st.markdown("""
<div class="postcard postcard-accent fade-in">
    <h1 class="text-gradient">Your Rhythmia Wrapped</h1>
    <p class="postcard-subtitle">
        A deeper look into your musical moods and moments.
    </p>
</div>
""", unsafe_allow_html=True)

# -----------------------
# MOOD SECTION
# -----------------------
ok, mood_data = get_mood_distribution()

if ok:
    mood_dist = mood_data["mood_distribution"]

    df = pd.DataFrame([
        {"Mood": mood, "Percentage": data["percentage"]}
        for mood, data in mood_dist.items()
    ])

    top_mood = df.sort_values("Percentage", ascending=False).iloc[0]["Mood"]

    st.markdown("""
    <div class="postcard postcard-soft fade-in">
        <h2 class="postcard-title">🎨 Your Listening Mood</h2>
        <p class="postcard-subtitle">
            The emotional palette of your music choices.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.bar_chart(df.set_index("Mood"))

    st.markdown(
        f"""
        <div class="metric-pill metric-pill-primary metric-pill-large fade-in">
            Top vibe: {top_mood}
        </div>
        """,
        unsafe_allow_html=True
    )
else:
    st.warning("Upload your Spotify CSV on the main page to see mood insights.")

st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)

# -----------------------
# LISTENING STATS
# -----------------------
ok, stats = get_stats()

if ok:
    st.markdown("""
    <div class="postcard fade-in">
        <h2 class="postcard-title">📊 Listening Snapshot</h2>
        <p class="postcard-subtitle">
            How your year sounded in numbers.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tracks", stats.get("total_tracks", 0))
    col2.metric("Unique Artists", stats.get("unique_artists", 0))
    if "total_duration" in stats:
        col3.metric("Total Hours", stats["total_duration"]["hours"])

st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)

# -----------------------
# TOP ARTISTS
# -----------------------
ok, artists = get_top_artists()

if ok:
    st.markdown("""
    <div class="postcard postcard-highlight fade-in">
        <h2 class="postcard-title">🎤 Top Artists</h2>
        <p class="postcard-subtitle">
            The voices that defined your year.
        </p>
    </div>
    """, unsafe_allow_html=True)

    for artist in artists["top_artists"]:
        st.markdown(
            f"""
            <div class="postcard fade-in">
                <h3>{artist['rank']}. {artist['artist']}</h3>
                <small>
                    {artist['track_count']} tracks • {artist['percentage']}%
                </small>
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
        Music fades, memories stay.<br>
        <small>Rhythmia Wrapped</small>
    </p>
</div>
""", unsafe_allow_html=True)
