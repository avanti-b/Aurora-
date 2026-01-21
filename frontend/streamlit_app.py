import streamlit as st
import requests
import pandas as pd
import sys
from pathlib import Path

# -----------------------
# Path fix
# -----------------------
project_root = Path(__file__).parent.parent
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
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout=PAGE_LAYOUT
)

# Apply global CSS
st.markdown(SPOTIFY_CSS, unsafe_allow_html=True)

# -----------------------
# API helpers (UNCHANGED)
# -----------------------
def check_api_health():
    try:
        r = requests.get(f"{API_BASE_URL}/health", timeout=5)
        return r.status_code == 200, r.json()
    except:
        return False, None

def upload_csv_file(file):
    try:
        r = requests.post(f"{API_BASE_URL}/upload", files={"file": file}, timeout=30)
        return r.status_code == 200, r.json()
    except Exception as e:
        return False, str(e)

def get_mood_distribution():
    r = requests.get(f"{API_BASE_URL}/mood-distribution", timeout=10)
    return r.status_code == 200, r.json()

def get_stats():
    r = requests.get(f"{API_BASE_URL}/stats", timeout=10)
    return r.status_code == 200, r.json()

def get_top_artists():
    r = requests.get(f"{API_BASE_URL}/top-artists?n=10", timeout=10)
    return r.status_code == 200, r.json()

# -----------------------
# SIDEBAR CONTENT
# -----------------------
with st.sidebar:
    st.markdown("<h1>🎶 Rhythmia</h1>", unsafe_allow_html=True)
    st.markdown(
        "<p>A warm, reflective view of your music habits.</p>",
        unsafe_allow_html=True
    )
    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("**✨ What you can do**")
    st.markdown("- Upload your Spotify CSV")
    st.markdown("- Explore mood insights")
    st.markdown("- Discover listening patterns")

# -----------------------
# HERO POSTCARD
# -----------------------
st.markdown("""
<div class="postcard postcard-accent fade-in">
    <h1 class="text-gradient">Rhythmia Wrapped</h1>
    <p class="postcard-subtitle">
        Your music journey, captured in warm postcards and gentle insights.
    </p>
</div>
""", unsafe_allow_html=True)

# -----------------------
# API STATUS
# -----------------------
ok, health = check_api_health()
if not ok:
    st.error("⚠️ Backend not running. Please start Flask API on port 5000.")
    st.stop()

# -----------------------
# UPLOAD SECTION
# -----------------------
st.markdown("""
<div class="postcard postcard-soft fade-in">
    <h2 class="postcard-title">📮 Upload Your Spotify Data</h2>
    <p>Drop your playlist CSV and let Rhythmia read your musical story.</p>
</div>
""", unsafe_allow_html=True)

uploaded = st.file_uploader("Upload Spotify CSV", type=["csv"])

if uploaded:
    with st.spinner("Reading your music story..."):
        success, result = upload_csv_file(uploaded)

    if success:
        st.session_state["uploaded"] = True
        st.markdown(
            f"<div class='metric-pill metric-pill-primary metric-pill-large fade-in'>"
            f"{result['rows']} tracks uploaded successfully"
            f"</div>",
            unsafe_allow_html=True
        )
    else:
        st.error(result)

st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)

# -----------------------
# MOOD ANALYSIS
# -----------------------
if st.session_state.get("uploaded"):
    ok, mood_data = get_mood_distribution()
    if ok:
        mood_dist = mood_data["mood_distribution"]

        df = pd.DataFrame([
            {"Mood": m, "Percentage": v["percentage"]}
            for m, v in mood_dist.items()
        ])

        top_mood = df.sort_values("Percentage", ascending=False).iloc[0]["Mood"]

        st.markdown("""
        <div class="postcard postcard-accent fade-in">
            <h2 class="postcard-title">🎨 Your Listening Mood</h2>
            <p class="postcard-subtitle">
                The emotional colors of your music choices.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.bar_chart(df.set_index("Mood"))

        st.markdown(
            f"<div class='metric-pill metric-pill-large fade-in'>"
            f"Top vibe: <strong>{top_mood}</strong>"
            f"</div>",
            unsafe_allow_html=True
        )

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
            A quick look at how you spend time with music.
        </p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("Tracks", stats.get("total_tracks", 0))
    c2.metric("Artists", stats.get("unique_artists", 0))
    if "total_duration" in stats:
        c3.metric("Hours", stats["total_duration"]["hours"])

st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)

# -----------------------
# TOP ARTISTS
# -----------------------
ok, artists = get_top_artists()
if ok:
    st.markdown("""
    <div class="postcard postcard-highlight fade-in">
        <h2 class="postcard-title">🎤 Your Top Artists</h2>
        <p class="postcard-subtitle">
            The voices that shaped your soundtrack.
        </p>
    </div>
    """, unsafe_allow_html=True)

    for a in artists["top_artists"]:
        st.markdown(
            f"""
            <div class="postcard fade-in">
                <h3>{a['rank']}. {a['artist']}</h3>
                <small>{a['track_count']} tracks • {a['percentage']}%</small>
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
        Made with 🎶, ☕ and quiet moments.<br>
        <small>Rhythmia Wrapped</small>
    </p>
</div>
""", unsafe_allow_html=True)
