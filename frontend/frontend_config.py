"""
Frontend Configuration and Styling
Rhythmia Wrapped – Enhanced Warm Postcard Aesthetic
"""

# =======================
# API Configuration
# =======================
API_BASE_URL = "http://localhost:5000"
API_TIMEOUT = 10

# =======================
# App Metadata
# =======================
APP_TITLE = "Rhythmia Wrapped"
APP_ICON = "🎶"
PAGE_LAYOUT = "wide"

# =======================
# Enhanced Warm Color Palette
# =======================
COLORS = {
    "bg_main": "#FDF8F3",           # Warmer cream
    "bg_gradient": "#F7EFE5",       # Peachy cream
    "card_bg": "#FFFFFF",           # Pure white
    "card_secondary": "#FFFBF5",    # Warm white
    "accent_primary": "#D4775E",    # Warm terracotta
    "accent_secondary": "#8FAD88",  # Soft sage
    "accent_tertiary": "#E8B59B",   # Peachy tan
    "accent_soft": "#F4D3B0",       # Golden sand
    "accent_blush": "#E5A1A5",      # Soft coral
    "accent_deep": "#B8654D",       # Deep clay
    "text_main": "#2D2D2D",         # Rich charcoal
    "text_secondary": "#5A5A5A",    # Medium grey
    "text_muted": "#8B8B8B",        # Light grey
    "divider": "#E8DED0",           # Warm divider
    "success": "#7FB685",
    "error": "#E36414",
    "shadow": "rgba(212, 119, 94, 0.12)"  # Warm shadow
}

# =======================
# ENHANCED GLOBAL CSS
# =======================
SPOTIFY_CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Inter:wght@300;400;500;600;700&family=Crimson+Pro:wght@400;600&display=swap');

* {{
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
}}

html, body {{
    background-color: {COLORS['bg_main']};
}}

.stApp {{
    background: linear-gradient(165deg, {COLORS['bg_main']} 0%, {COLORS['bg_gradient']} 100%);
    font-family: 'Inter', sans-serif;
}}

h1 {{
    font-family: 'Playfair Display', serif;
    color: {COLORS['text_main']};
    font-weight: 700;
    letter-spacing: -0.02em;
    line-height: 1.2;
}}

h2 {{
    font-family: 'Playfair Display', serif;
    color: {COLORS['text_main']};
    font-weight: 600;
    letter-spacing: -0.01em;
}}

h3 {{
    font-family: 'Crimson Pro', serif;
    color: {COLORS['text_secondary']};
    font-weight: 600;
    letter-spacing: 0.01em;
}}

p, span, li {{
    color: {COLORS['text_main']};
    line-height: 1.7;
}}

small {{
    color: {COLORS['text_muted']};
    font-size: 0.875rem;
}}

/* =======================
   ENHANCED SIDEBAR – ELEGANT FLOATING PANEL
======================= */

section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, {COLORS['card_bg']} 0%, {COLORS['card_secondary']} 100%);
    margin: 24px 16px 24px 24px;
    border-radius: 28px;
    box-shadow: 
        0 8px 32px {COLORS['shadow']},
        0 2px 8px rgba(0,0,0,0.04),
        inset 0 1px 0 rgba(255,255,255,0.8);
    border: 1px solid {COLORS['divider']};
    backdrop-filter: blur(10px);
}}

section[data-testid="stSidebar"] > div {{
    padding: 32px 24px !important;
}}

section[data-testid="stSidebar"] * {{
    color: {COLORS['text_main']} !important;
}}

section[data-testid="stSidebar"] h1 {{
    font-family: 'Playfair Display', serif;
    font-size: 2rem;
    margin-bottom: 8px;
    background: linear-gradient(135deg, {COLORS['accent_primary']}, {COLORS['accent_blush']});
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}}

section[data-testid="stSidebar"] h2 {{
    font-family: 'Crimson Pro', serif;
    font-size: 1.3rem;
    color: {COLORS['text_secondary']} !important;
    margin-top: 24px;
    margin-bottom: 12px;
    padding-bottom: 8px;
    border-bottom: 2px solid {COLORS['divider']};
}}

section[data-testid="stSidebar"] p {{
    font-size: 0.95rem;
    line-height: 1.6;
    color: {COLORS['text_secondary']} !important;
}}

/* Sidebar decorative accent */
section[data-testid="stSidebar"]::before {{
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 6px;
    background: linear-gradient(90deg, 
        {COLORS['accent_primary']}, 
        {COLORS['accent_soft']}, 
        {COLORS['accent_secondary']}
    );
    border-radius: 28px 28px 0 0;
}}

/* =======================
   ENHANCED BUTTONS
======================= */

.stButton > button {{
    background: linear-gradient(135deg, {COLORS['accent_primary']} 0%, {COLORS['accent_blush']} 100%);
    color: white;
    padding: 14px 32px;
    border-radius: 999px;
    font-weight: 600;
    font-size: 1rem;
    border: none;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 
        0 4px 14px {COLORS['shadow']},
        0 1px 3px rgba(0,0,0,0.08);
    text-transform: none;
    letter-spacing: 0.02em;
}}

.stButton > button:hover {{
    transform: translateY(-3px) scale(1.02);
    box-shadow: 
        0 12px 28px {COLORS['shadow']},
        0 4px 12px rgba(0,0,0,0.12);
    background: linear-gradient(135deg, {COLORS['accent_deep']} 0%, {COLORS['accent_primary']} 100%);
}}

.stButton > button:active {{
    transform: translateY(-1px);
}}

/* Secondary button style */
.stButton > button[kind="secondary"] {{
    background: {COLORS['card_bg']};
    color: {COLORS['accent_primary']};
    border: 2px solid {COLORS['accent_primary']};
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}}

.stButton > button[kind="secondary"]:hover {{
    background: {COLORS['card_secondary']};
    border-color: {COLORS['accent_deep']};
}}

/* =======================
   ENHANCED POSTCARD CARDS
======================= */

.postcard {{
    background: {COLORS['card_bg']};
    border-radius: 32px;
    padding: 40px;
    margin: 32px 0;
    box-shadow: 
        0 20px 60px {COLORS['shadow']},
        0 4px 16px rgba(0,0,0,0.06),
        inset 0 1px 0 rgba(255,255,255,0.9);
    border: 1px solid {COLORS['divider']};
    display: flex;
    flex-direction: column;
    gap: 20px;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
    position: relative;
    overflow: hidden;
}}

.postcard::before {{
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
    background: linear-gradient(90deg, 
        {COLORS['accent_primary']}, 
        {COLORS['accent_soft']},
        {COLORS['accent_secondary']}
    );
    opacity: 0;
    transition: opacity 0.3s ease;
}}

.postcard:hover {{
    transform: translateY(-4px);
    box-shadow: 
        0 28px 80px {COLORS['shadow']},
        0 8px 24px rgba(0,0,0,0.08);
}}

.postcard:hover::before {{
    opacity: 1;
}}

.postcard-accent {{
    border-left: 8px solid {COLORS['accent_primary']};
    background: linear-gradient(135deg, {COLORS['card_bg']} 0%, {COLORS['card_secondary']} 100%);
}}

.postcard-soft {{
    background: linear-gradient(160deg, 
        {COLORS['card_bg']} 0%, 
        {COLORS['card_secondary']} 50%,
        rgba(244, 211, 176, 0.2) 100%
    );
}}

.postcard-highlight {{
    background: linear-gradient(135deg,
        {COLORS['card_bg']} 0%,
        rgba(212, 119, 94, 0.05) 100%
    );
    border: 2px solid {COLORS['accent_tertiary']};
}}

.postcard-title {{
    font-size: 2.2rem;
    font-family: 'Playfair Display', serif;
    color: {COLORS['text_main']};
    margin-bottom: 8px;
    font-weight: 700;
}}

.postcard-subtitle {{
    font-size: 1.1rem;
    color: {COLORS['text_secondary']};
    font-weight: 500;
    margin-bottom: 16px;
}}

/* =======================
   ENHANCED METRIC PILLS
======================= */

.metric-pill {{
    display: inline-block;
    background: linear-gradient(135deg, {COLORS['accent_secondary']} 0%, {COLORS['accent_soft']} 100%);
    padding: 12px 24px;
    border-radius: 999px;
    font-weight: 600;
    font-size: 1rem;
    color: {COLORS['text_main']};
    width: fit-content;
    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    transition: all 0.3s ease;
}}

.metric-pill:hover {{
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(0,0,0,0.12);
}}

.metric-pill-primary {{
    background: linear-gradient(135deg, {COLORS['accent_primary']} 0%, {COLORS['accent_blush']} 100%);
    color: white;
}}

.metric-pill-large {{
    padding: 16px 32px;
    font-size: 1.3rem;
}}

/* =======================
   DIVIDERS & SPACING
======================= */

hr {{
    border: none;
    height: 2px;
    background: linear-gradient(90deg, 
        transparent, 
        {COLORS['divider']}, 
        transparent
    );
    margin: 32px 0;
}}

.section-divider {{
    height: 3px;
    background: linear-gradient(90deg,
        {COLORS['accent_primary']},
        {COLORS['accent_soft']},
        {COLORS['accent_secondary']}
    );
    border-radius: 999px;
    margin: 40px 0;
    opacity: 0.6;
}}

/* =======================
   INPUT FIELDS
======================= */

.stTextInput > div > div > input,
.stSelectbox > div > div > div,
.stMultiSelect > div > div > div {{
    border-radius: 16px !important;
    border: 2px solid {COLORS['divider']} !important;
    padding: 12px 16px !important;
    background: {COLORS['card_bg']} !important;
    transition: all 0.3s ease !important;
}}

.stTextInput > div > div > input:focus,
.stSelectbox > div > div > div:focus,
.stMultiSelect > div > div > div:focus {{
    border-color: {COLORS['accent_primary']} !important;
    box-shadow: 0 0 0 3px rgba(212, 119, 94, 0.1) !important;
}}

/* =======================
   STREAMLIT ELEMENTS
======================= */

.stProgress > div > div > div {{
    background: linear-gradient(90deg, {COLORS['accent_primary']}, {COLORS['accent_soft']});
    border-radius: 999px;
}}

.stAlert {{
    border-radius: 20px;
    border-left: 6px solid {COLORS['accent_primary']};
    background: {COLORS['card_secondary']};
    padding: 20px;
}}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {{
    gap: 8px;
    background: {COLORS['card_secondary']};
    padding: 8px;
    border-radius: 16px;
}}

.stTabs [data-baseweb="tab"] {{
    border-radius: 12px;
    padding: 12px 24px;
    font-weight: 600;
    color: {COLORS['text_secondary']};
}}

.stTabs [aria-selected="true"] {{
    background: linear-gradient(135deg, {COLORS['accent_primary']}, {COLORS['accent_blush']}) !important;
    color: white !important;
}}

/* =======================
   HIDE BRANDING
======================= */

footer {{ visibility: hidden; }}
#MainMenu {{ visibility: hidden; }}
header {{ visibility: hidden; }}

/* =======================
   MOBILE RESPONSIVENESS
======================= */

@media (max-width: 768px) {{
    .postcard {{
        padding: 24px;
        border-radius: 24px;
    }}
    
    .postcard-title {{
        font-size: 1.6rem;
    }}
    
    section[data-testid="stSidebar"] {{
        margin: 12px;
        border-radius: 20px;
    }}
}}

/* =======================
   CUSTOM UTILITY CLASSES
======================= */

.text-gradient {{
    background: linear-gradient(135deg, {COLORS['accent_primary']}, {COLORS['accent_blush']});
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}}

.glow {{
    box-shadow: 0 0 20px rgba(212, 119, 94, 0.3);
}}

.fade-in {{
    animation: fadeIn 0.6s ease-in;
}}

@keyframes fadeIn {{
    from {{ opacity: 0; transform: translateY(10px); }}
    to {{ opacity: 1; transform: translateY(0); }}
}}
</style>
"""