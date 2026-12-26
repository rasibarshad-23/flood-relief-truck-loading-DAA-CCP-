import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
from pathlib import Path
import html
import base64

from algorithms.greedy import greedy_loading
from algorithms.dynamic_programming import dynamic_programming_loading
from algorithms.brute_force import brute_force_loading


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="ReliefOps | Flood Relief Management",
    page_icon="🚛",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# PATHS AND CONSTANTS
# =========================================================

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
RESULTS_FILE = BASE_DIR / "data" / "results" / "benchmark_results.csv"

DEFAULT_ITEMS = [
    {"name": "Food Packages", "weight": 10, "value": 60},
    {"name": "Medical Kits", "weight": 5, "value": 50},
    {"name": "Blankets", "weight": 20, "value": 80},
    {"name": "Clean Water", "weight": 15, "value": 70},
    {"name": "First Aid Boxes", "weight": 8, "value": 65},
]

NAVY = "#102A43"
BLUE = "#2563EB"
DARK_BLUE = "#1D4ED8"
LIGHT_BLUE = "#EFF6FF"
PALE_BLUE = "#DBEAFE"
BACKGROUND = "#F5F8FC"
TEXT = "#263D59"
MUTED = "#64748B"
BORDER = "#DFE8F2"
WHITE = "#FFFFFF"


# =========================================================
# SESSION STATE
# =========================================================

if "relief_items" not in st.session_state:
    st.session_state["relief_items"] = [
        item.copy() for item in DEFAULT_ITEMS
    ]

if "truck_capacity" not in st.session_state:
    st.session_state["truck_capacity"] = 50

if "page" not in st.session_state:
    st.session_state["page"] = "Dashboard"

if "scroll_to_top" not in st.session_state:
    st.session_state["scroll_to_top"] = False


# =========================================================
# GLOBAL STYLING
# =========================================================

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

    :root {
        --navy: #102A43;
        --blue: #2563EB;
        --dark-blue: #1D4ED8;
        --light-blue: #EFF6FF;
        --pale-blue: #DBEAFE;
        --background: #F5F8FC;
        --text: #263D59;
        --muted: #64748B;
        --border: #DFE8F2;
        --white: #FFFFFF;
    }

    /* -----------------------------------------------------
       BASE LAYOUT
    ----------------------------------------------------- */

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background: var(--background);
        color: var(--text);
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    [data-testid="stMainBlockContainer"] {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 3.5rem;
        padding-left: 2.5rem;
        padding-right: 2.5rem;
    }

    /* Consistent spacing between Streamlit blocks */
    [data-testid="stMainBlockContainer"] [data-testid="stVerticalBlock"] {
        gap: 1.15rem;
    }

    [data-testid="stMainBlockContainer"] [data-testid="stHorizontalBlock"] {
        gap: 1.25rem;
        align-items: stretch;
    }

    [data-testid="stMainBlockContainer"] [data-testid="stElementContainer"] {
        margin-bottom: 0.15rem;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 15px;
        border-color: var(--border);
    }

    /* -----------------------------------------------------
       SIDEBAR
    ----------------------------------------------------- */

    [data-testid="stSidebar"] {
        background: var(--navy);
        border-right: 1px solid #1C3B57;
    }

    [data-testid="stSidebar"] > div:first-child {
        background: var(--navy);
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #DCE8F5;
    }

    [data-testid="stSidebar"] label {
        color: #EAF2FA !important;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: var(--white) !important;
    }

    [data-testid="stSidebar"] .stButton > button {
        width: 100%;
        min-height: 46px;
        padding: 10px 14px;
        background: #173B5C !important;
        color: var(--white) !important;
        border: 1px solid #315575 !important;
        border-radius: 10px !important;
        font-weight: 600;
        text-align: left;
        transition: background 0.2s ease, border-color 0.2s ease;
    }

    [data-testid="stSidebar"] .stButton > button:hover {
        background: var(--blue) !important;
        border-color: var(--blue) !important;
        color: var(--white) !important;
    }

    [data-testid="stSidebar"] .stButton > button:focus,
    [data-testid="stSidebar"] .stButton > button:focus-visible {
        outline: 2px solid #93C5FD !important;
        outline-offset: 2px;
        box-shadow: none !important;
    }

    [data-testid="stSidebar"] .stNumberInput input {
        background: #173B5C !important;
        color: var(--white) !important;
        border: 1px solid #42627E !important;
    }

    [data-testid="stSidebar"] [data-testid="stNumberInput"] button {
        background: #244B6B !important;
        color: white !important;
        border: 1px solid #42627E !important;
    }

    [data-testid="stSidebar"] hr {
        border-color: #31516D !important;
    }

    /* -----------------------------------------------------
       TYPOGRAPHY
    ----------------------------------------------------- */

    h1, h2, h3, h4 {
        color: var(--navy) !important;
        font-family: 'Manrope', sans-serif !important;
        font-weight: 800 !important;
    }

    p, li {
        color: var(--text);
    }

    .page-eyebrow {
        color: var(--blue);
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.8px;
        text-transform: uppercase;
        margin-bottom: 10px;
    }

    .page-title {
        color: var(--navy);
        font-family: 'Manrope', sans-serif;
        font-size: 32px;
        font-weight: 800;
        line-height: 1.25;
        margin: 0;
    }

    .page-description {
        color: var(--muted);
        font-size: 14px;
        line-height: 1.75;
        margin-top: 10px;
        margin-bottom: 30px;
    }

    /* -----------------------------------------------------
       HERO
    ----------------------------------------------------- */

    .hero {
        background: linear-gradient(
            115deg,
            #102A43 0%,
            #174A78 65%,
            #2563EB 100%
        );
        border-radius: 18px;
        padding: 42px;
        color: white;
        min-height: 265px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 28px;
        overflow: hidden;
        margin: 4px 0 32px 0;
        box-shadow: 0 10px 28px rgba(16, 42, 67, 0.10);
    }

    .hero-content {
        max-width: 650px;
    }

    .hero-kicker {
        color: #BFDBFE;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 15px;
    }

    .hero-title {
        color: white;
        font-family: 'Manrope', sans-serif;
        font-size: 37px;
        line-height: 1.2;
        font-weight: 800;
        margin-bottom: 15px;
    }

    .hero-description {
        color: #E2EDFA;
        font-size: 14px;
        line-height: 1.85;
        max-width: 550px;
    }

    .hero-truck {
        font-size: 100px;
        line-height: 1;
        padding: 12px;
        filter: drop-shadow(0 12px 12px rgba(0,0,0,0.18));
    }

    /* -----------------------------------------------------
       METRIC CARDS
    ----------------------------------------------------- */

    .metric-card {
        background: var(--white);
        border: 1px solid var(--border);
        border-radius: 15px;
        padding: 25px 23px;
        min-height: 138px;
        height: 100%;
        box-shadow: 0 4px 14px rgba(16, 42, 67, 0.045);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(16, 42, 67, 0.075);
    }

    .metric-label {
        color: var(--muted);
        font-size: 12px;
        font-weight: 700;
        margin-bottom: 15px;
    }

    .metric-value {
        color: var(--navy);
        font-family: 'Manrope', sans-serif;
        font-size: 28px;
        font-weight: 800;
        line-height: 1.2;
        overflow-wrap: anywhere;
    }

    .metric-note {
        color: var(--blue);
        font-size: 11px;
        font-weight: 600;
        margin-top: 10px;
    }

    /* -----------------------------------------------------
       CONTENT PANELS
    ----------------------------------------------------- */

    .panel {
        width: 100%;
        box-sizing: border-box;
        background: var(--white);
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 27px;
        margin: 12px 0 26px 0;
        box-shadow: 0 4px 14px rgba(16, 42, 67, 0.04);
    }

    .panel-title {
        color: var(--navy);
        font-family: 'Manrope', sans-serif;
        font-size: 18px;
        font-weight: 800;
        margin-bottom: 8px;
    }

    .panel-subtitle {
        color: var(--muted);
        font-size: 12px;
        line-height: 1.7;
        margin-bottom: 20px;
    }

    .section-heading {
        color: var(--navy);
        font-family: 'Manrope', sans-serif;
        font-size: 20px;
        font-weight: 800;
        line-height: 1.35;
        margin-top: 34px;
        margin-bottom: 7px;
    }

    .section-caption {
        color: var(--muted);
        font-size: 13px;
        line-height: 1.7;
        margin-bottom: 20px;
    }

    /* -----------------------------------------------------
       CAPACITY BAR
    ----------------------------------------------------- */

    .capacity-track {
        width: 100%;
        height: 14px;
        background: var(--pale-blue);
        border-radius: 20px;
        overflow: hidden;
        margin: 18px 0 13px 0;
    }

    .capacity-fill {
        height: 100%;
        background: linear-gradient(90deg, #1D4ED8, #60A5FA);
        border-radius: 20px;
        transition: width 0.3s ease;
    }

    .capacity-info {
        display: flex;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 12px;
        color: var(--muted);
        font-size: 12px;
        font-weight: 600;
    }

    /* -----------------------------------------------------
       ALGORITHM CARDS
    ----------------------------------------------------- */

    .algorithm-card {
        box-sizing: border-box;
        width: 100%;
        background: white;
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: 27px;
        min-height: 185px;
        height: 100%;
        box-shadow: 0 4px 14px rgba(16, 42, 67, 0.04);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }

    .algorithm-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(16, 42, 67, 0.07);
    }

    .algorithm-label {
        color: var(--blue);
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 1.2px;
        margin-bottom: 13px;
    }

    .algorithm-name {
        color: var(--navy);
        font-family: 'Manrope', sans-serif;
        font-size: 20px;
        font-weight: 800;
        margin-bottom: 12px;
    }

    .algorithm-description {
        color: var(--muted);
        font-size: 13px;
        line-height: 1.85;
    }

    /* -----------------------------------------------------
       BUTTONS
    ----------------------------------------------------- */

    .stButton > button,
    .stDownloadButton > button,
    .stFormSubmitButton > button {
        background: var(--blue) !important;
        color: white !important;
        border: 1px solid var(--blue) !important;
        border-radius: 9px !important;
        font-weight: 700 !important;
        min-height: 43px;
        padding: 9px 18px;
        transition: background 0.2s ease, box-shadow 0.2s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover,
    .stFormSubmitButton > button:hover {
        background: var(--dark-blue) !important;
        border-color: var(--dark-blue) !important;
        color: white !important;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.16);
    }

    .stButton > button:focus,
    .stButton > button:focus-visible,
    .stDownloadButton > button:focus,
    .stFormSubmitButton > button:focus {
        outline: 2px solid #93C5FD !important;
        outline-offset: 2px;
        box-shadow: none !important;
    }

    /* -----------------------------------------------------
       INPUTS AND SELECTORS
    ----------------------------------------------------- */

    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea,
    .stSelectbox div[data-baseweb="select"] > div,
    .stMultiSelect div[data-baseweb="select"] > div {
        background: white !important;
        color: var(--text) !important;
        border-color: var(--border) !important;
        border-radius: 9px !important;
    }

    .stTextInput label,
    .stNumberInput label,
    .stSelectbox label,
    .stMultiSelect label,
    .stTextArea label {
        color: var(--navy) !important;
        font-weight: 600 !important;
    }

    /* Remove default pink/red focus rings */
    input:focus,
    textarea:focus,
    [data-baseweb="select"]:focus-within,
    [data-baseweb="input"]:focus-within {
        border-color: var(--blue) !important;
        box-shadow: 0 0 0 1px var(--blue) !important;
    }

    /* Multiselect selected tags */
    [data-baseweb="tag"] {
        background: var(--pale-blue) !important;
        color: var(--navy) !important;
    }

    [data-baseweb="tag"] span {
        color: var(--navy) !important;
    }

    /* -----------------------------------------------------
       TABLES
    ----------------------------------------------------- */

    [data-testid="stDataFrame"] {
        border: 1px solid var(--border);
        border-radius: 12px;
        overflow: hidden;
        margin-top: 8px;
        margin-bottom: 22px;
    }

    /* -----------------------------------------------------
       ALERTS
    ----------------------------------------------------- */

    [data-testid="stAlert"] {
        background: var(--light-blue) !important;
        border: 1px solid var(--pale-blue) !important;
        border-radius: 11px !important;
        color: var(--navy) !important;
        margin: 12px 0 18px 0;
    }

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] div,
    [data-testid="stAlert"] span {
        color: var(--navy) !important;
    }

    [data-testid="stAlert"] svg {
        fill: var(--blue) !important;
        color: var(--blue) !important;
    }

    /* -----------------------------------------------------
       EXPANDERS
    ----------------------------------------------------- */

    [data-testid="stExpander"] {
        background: white !important;
        border: 1px solid var(--border) !important;
        border-radius: 12px !important;
        margin: 10px 0 16px 0;
        overflow: hidden;
    }

    [data-testid="stExpander"] summary {
        color: var(--navy) !important;
        font-weight: 700 !important;
    }

    /* -----------------------------------------------------
       CHARTS AND IMAGES
    ----------------------------------------------------- */

    [data-testid="stVegaLiteChart"],
    [data-testid="stArrowVegaLiteChart"],
    [data-testid="stImage"] {
        border-radius: 12px;
        overflow: hidden;
    }

    /* -----------------------------------------------------
       DIVIDERS AND FOOTER
    ----------------------------------------------------- */

    hr {
        border-color: var(--border) !important;
        margin-top: 28px !important;
        margin-bottom: 28px !important;
    }

    .footer {
        text-align: center;
        color: var(--muted);
        font-size: 11px;
        line-height: 1.9;
        padding: 30px 0 10px 0;
        border-top: 1px solid var(--border);
        margin-top: 48px;
    }

    /* -----------------------------------------------------
       RESPONSIVE LAYOUT
    ----------------------------------------------------- */

    @media (max-width: 900px) {
        [data-testid="stMainBlockContainer"] {
            padding-left: 1.5rem;
            padding-right: 1.5rem;
        }

        .hero {
            padding: 30px;
        }

        .hero-title {
            font-size: 31px;
        }

        .hero-truck {
            font-size: 75px;
        }
    }

    @media (max-width: 700px) {
        [data-testid="stMainBlockContainer"] {
            padding-top: 1.3rem;
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .hero {
            padding: 24px;
            min-height: auto;
        }

        .hero-title {
            font-size: 26px;
        }

        .hero-truck {
            font-size: 48px;
        }

        .page-title {
            font-size: 26px;
        }

        .metric-card {
            padding: 19px;
        }

        .metric-value {
            font-size: 24px;
        }

        .panel,
        .algorithm-card {
            padding: 20px;
        }

        .section-heading {
            margin-top: 26px;
        }
    }

    /* Alerts: override Streamlit's inner dark fill */
    [data-testid="stAlertContainer"],
    [data-testid="stAlert"] [data-baseweb="notification"] {
        background: var(--light-blue) !important;
        color: var(--navy) !important;
    }
    [data-testid="stAlert"] { margin: 8px 0 14px 0; padding: 0 !important; overflow: hidden; }

    .outcome-result {
        margin-top: 18px;
        padding: 18px 20px;
        background: var(--light-blue);
        border: 1px solid var(--pale-blue);
        border-radius: 12px;
    }
    .outcome-label { color: var(--navy); font-size: 14px; font-weight: 600; }
    .outcome-value {
        color: var(--blue);
        font-family: 'Manrope', sans-serif;
        font-size: 36px;
        font-weight: 800;
        font-variant-numeric: tabular-nums;
        margin-top: 4px;
    }

    [data-testid="stSidebar"] .stButton button {
        justify-content: flex-start;
        border-radius: 10px;
        transition: background-color 0.15s ease;
    }
    .stButton button:focus-visible {
        outline: 3px solid #60A5FA !important;
        outline-offset: 2px;
    }
    .metric-value { font-variant-numeric: tabular-nums; }

    /* -----------------------------------------------------
       MOTION AND POLISH
    ----------------------------------------------------- */
    @keyframes rise { from { opacity: 0; translate: 0 14px; } to { opacity: 1; translate: 0 0; } }
    @keyframes drive { 0%, 100% { translate: 0 0; } 50% { translate: 10px -3px; } }
    @keyframes fill { from { width: 0; } }

    .hero, .page-title, .page-description { animation: rise 0.45s ease-out both; }
    .metric-card, .algorithm-card, .panel { animation: rise 0.5s ease-out both; }
    [data-testid="stColumn"]:nth-child(2) .metric-card { animation-delay: 0.07s; }
    [data-testid="stColumn"]:nth-child(3) .metric-card { animation-delay: 0.14s; }
    [data-testid="stColumn"]:nth-child(4) .metric-card { animation-delay: 0.21s; }

    .hero-truck { animation: drive 3.2s ease-in-out infinite; }
    .capacity-fill { animation: fill 0.9s ease-out; }

    .algorithm-card, .panel {
        transition: box-shadow 0.2s ease, border-color 0.2s ease, transform 0.2s ease;
    }
    .algorithm-card:hover, .panel:hover {
        transform: translateY(-2px);
        border-color: #93C5FD;
        box-shadow: 0 10px 26px rgba(16, 42, 67, 0.09);
    }
    .metric-card:hover { border-color: #93C5FD; }

    .stButton button {
        border-radius: 10px;
        font-weight: 600;
        transition: transform 0.15s ease, box-shadow 0.15s ease, background-color 0.15s ease;
    }
    .stButton button:hover { box-shadow: 0 6px 16px rgba(37, 99, 235, 0.22); }
    .stButton button:active { transform: scale(0.98); }
    [data-testid="stSidebar"] .stButton button:hover { transform: translateX(4px); }

    [data-testid="stExpander"] { transition: border-color 0.2s ease; }
    [data-testid="stExpander"]:hover { border-color: #93C5FD !important; }

    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after { animation: none !important; transition: none !important; }
    }

    /* -----------------------------------------------------
       INPUTS, DROPDOWNS, TAGS AND MAIN BUTTONS
    ----------------------------------------------------- */
    [data-testid="stMain"] [data-baseweb="input"],
    [data-testid="stMain"] [data-baseweb="base-input"],
    [data-testid="stMain"] [data-baseweb="select"] > div,
    [data-testid="stMain"] [data-testid="stNumberInputContainer"] {
        background: #FFFFFF !important;
        border-color: #CBDCF0 !important;
        border-radius: 11px !important;
        color: #102A43 !important;
    }
    [data-testid="stMain"] [data-baseweb="input"]:focus-within,
    [data-testid="stMain"] [data-baseweb="select"] > div:focus-within,
    [data-testid="stMain"] [data-testid="stNumberInputContainer"]:focus-within {
        border-color: #2563EB !important;
        box-shadow: 0 0 0 3px #DBEAFE !important;
    }
    [data-testid="stMain"] input,
    [data-testid="stMain"] [data-baseweb="select"] div {
        color: #102A43 !important;
        -webkit-text-fill-color: #102A43;
    }
    [data-testid="stMain"] input::placeholder {
        color: #94A3B8 !important;
        -webkit-text-fill-color: #94A3B8;
    }
    [data-testid="stMain"] svg { color: #2563EB; }

    [data-testid="stNumberInputStepUp"], [data-testid="stNumberInputStepDown"] {
        background: #EFF6FF !important;
        color: #1D4ED8 !important;
    }
    [data-testid="stNumberInputStepUp"]:hover, [data-testid="stNumberInputStepDown"]:hover {
        background: #DBEAFE !important;
    }

    /* Selected items as soft blue pills */
    [data-baseweb="tag"] {
        background: #DBEAFE !important;
        border: 1px solid #93C5FD !important;
        border-radius: 999px !important;
    }
    [data-baseweb="tag"] span, [data-baseweb="tag"] svg {
        color: #1E3A8A !important;
        -webkit-text-fill-color: #1E3A8A;
        fill: #1E3A8A;
    }

    /* Dropdown menu */
    [data-baseweb="popover"] ul, [role="listbox"] { background: #FFFFFF !important; }
    [role="option"], [role="option"] * { color: #102A43 !important; }
    [role="option"]:hover, [role="option"][aria-selected="true"] { background: #EFF6FF !important; }

    [data-testid="stForm"] {
        background: #FFFFFF;
        border: 1px solid #DFE8F2 !important;
        border-radius: 16px !important;
        box-shadow: 0 6px 20px rgba(16, 42, 67, 0.06);
        padding: 22px;
    }

    [data-testid="stMain"] .stButton button,
    [data-testid="stFormSubmitButton"] button {
        background: linear-gradient(135deg, #1D4ED8, #3B82F6) !important;
        border: 0 !important;
        border-radius: 11px !important;
        min-height: 46px;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.22);
    }
    [data-testid="stMain"] .stButton button *,
    [data-testid="stFormSubmitButton"] button * {
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }
    [data-testid="stMain"] .stButton button:hover,
    [data-testid="stFormSubmitButton"] button:hover {
        filter: brightness(1.08);
        box-shadow: 0 8px 20px rgba(37, 99, 235, 0.32);
    }

    .hero-emblem { width: 190px; max-width: 30%; height: auto; }
    .hero-kicker { color: #FBBF24 !important; }
    .hero {
        background: radial-gradient(circle at 85% 50%, rgba(96,165,250,0.35), transparent 45%),
                    linear-gradient(120deg, #0B1F33, #12395F 60%, #1D4ED8) !important;
        box-shadow: 0 14px 34px rgba(16, 42, 67, 0.22);
    }
    .metric-card { border-top: 3px solid #2563EB; }

    /* Sidebar capacity control */
    [data-testid="stSidebar"] [data-testid="stNumberInputContainer"] {
        background: #FFFFFF !important;
        border: 2px solid #3B82F6 !important;
        border-radius: 12px !important;
        overflow: hidden;
        height: 48px;
    }
    [data-testid="stSidebar"] [data-testid="stNumberInputContainer"] [data-baseweb="input"],
    [data-testid="stSidebar"] [data-testid="stNumberInputContainer"] [data-baseweb="base-input"] {
        background: #FFFFFF !important;
        border: 0 !important;
    }
    [data-testid="stSidebar"] [data-testid="stNumberInputContainer"] input {
        background: #FFFFFF !important;
        color: #102A43 !important;
        -webkit-text-fill-color: #102A43;
        font-size: 18px;
        font-weight: 700;
    }
    [data-testid="stSidebar"] [data-testid="stNumberInputStepDown"],
    [data-testid="stSidebar"] [data-testid="stNumberInputStepUp"] {
        background: #2563EB !important;
        color: #FFFFFF !important;
        border-left: 1px solid #93C5FD !important;
        width: 44px;
    }
    [data-testid="stSidebar"] [data-testid="stNumberInputStepDown"]:hover,
    [data-testid="stSidebar"] [data-testid="stNumberInputStepUp"]:hover {
        background: #1D4ED8 !important;
    }
    [data-testid="stSidebar"] [data-testid^="stNumberInputStep"] svg {
        color: #FFFFFF !important;
        fill: #FFFFFF !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# HELPER FUNCTIONS
# =========================================================

EMBLEM_SVG = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 120' fill='none' "
    "stroke='#FFFFFF' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'>"
    "<circle cx='60' cy='60' r='56' stroke-opacity='.25'/>"
    "<path d='M24 40h46v34H24zM70 50h15l12 13v11H70'/>"
    "<path d='M38 49h18v16H38zM47 49v7' stroke='#FBBF24'/>"
    "<circle cx='40' cy='76' r='7' fill='#12395F'/><circle cx='82' cy='76' r='7' fill='#12395F'/>"
    "<path d='M26 89q8.5-7 17 0t17 0 17 0 17 0' stroke='#93C5FD'/>"
    "<path d='M38 100q7.3-6 14.7 0t14.6 0 14.7 0' stroke='#93C5FD' stroke-opacity='.6'/>"
    "</svg>"
)
EMBLEM_URI = "data:image/svg+xml;base64," + base64.b64encode(EMBLEM_SVG.encode()).decode()


def render_html(content):
    st.markdown(content, unsafe_allow_html=True)


def safe_text(value):
    return html.escape(str(value))


def get_items():
    return st.session_state["relief_items"]


def calculate_total_weight(items=None):
    items = get_items() if items is None else items
    return sum(int(item["weight"]) for item in items)


def calculate_total_value(items=None):
    items = get_items() if items is None else items
    return sum(int(item["value"]) for item in items)


def get_algorithm_results():
    items = get_items()
    capacity = int(st.session_state["truck_capacity"])

    greedy_result = greedy_loading(items, capacity)
    dp_result = dynamic_programming_loading(items, capacity)

    return greedy_result, dp_result


def algorithm_chart_colors(columns):
    """Return consistent theme colors for the algorithm chart series."""
    palette = {
        "greedy": DARK_BLUE,
        "dynamic programming": "#60A5FA",
        "dynamic_programming": "#60A5FA",
        "brute force": "#93C5FD",
        "brute_force": "#93C5FD",
    }

    return [
        palette.get(str(name).strip().lower(), BLUE)
        for name in columns
    ]


def themed_table(data, height=None):
    if data is None:
        st.info("No data available.")
        return

    if isinstance(data, pd.DataFrame):
        dataframe = data.copy()
    else:
        dataframe = pd.DataFrame(data)

    if dataframe.empty:
        st.info("No records available.")
        return

    styled = (
        dataframe.style
        .set_properties(**{
            "background-color": "#FFFFFF",
            "color": "#263D59",
            "border-color": "#DFE8F2",
            "font-size": "13px",
            "padding": "10px"
        })
        .set_table_styles([
            {
                "selector": "th",
                "props": [
                    ("background-color", "#102A43"),
                    ("color", "#FFFFFF"),
                    ("font-weight", "700"),
                    ("border-color", "#102A43"),
                    ("padding", "12px")
                ]
            },
            {
                "selector": "tbody tr:nth-child(even)",
                "props": [("background-color", "#EFF6FF")]
            },
            {
                "selector": "tbody tr:nth-child(odd)",
                "props": [("background-color", "#FFFFFF")]
            }
        ])
    )

    dataframe_args = {
        "use_container_width": True,
        "hide_index": True
    }

    if height is not None:
        dataframe_args["height"] = height

    st.dataframe(styled, **dataframe_args)


def metric_card(label, value, note=""):
    render_html(
        f"""
        <div class="metric-card">
            <div class="metric-label">{safe_text(label)}</div>
            <div class="metric-value">{safe_text(value)}</div>
            <div class="metric-note">{safe_text(note)}</div>
        </div>
        """
    )


def page_heading(eyebrow, title, description):
    render_html(
        f"""
        <div class="page-eyebrow">{safe_text(eyebrow)}</div>
        <div class="page-title">{safe_text(title)}</div>
        <div class="page-description">{safe_text(description)}</div>
        """
    )


def section_heading(title, description=""):
    render_html(
        f"""
        <div class="section-heading">{safe_text(title)}</div>
        <div class="section-caption">{safe_text(description)}</div>
        """
    )


def display_capacity_bar(used, capacity):
    capacity = max(int(capacity), 0)
    used = max(int(used), 0)

    percentage = min((used / capacity * 100), 100) if capacity else 0
    remaining = max(capacity - used, 0)

    render_html(
        f"""
        <div class="capacity-track">
            <div class="capacity-fill" style="width:{percentage:.1f}%"></div>
        </div>
        <div class="capacity-info">
            <span>{used} kg loaded ({percentage:.1f}%)</span>
            <span>{remaining} kg remaining</span>
        </div>
        """
    )


def result_items_dataframe(result):
    selected = result.get("selected_items", [])

    if not selected:
        return pd.DataFrame(
            columns=["Item", "Weight (kg)", "Value"]
        )

    rows = []

    for item in selected:
        rows.append({
            "Item": item.get("name", "Unknown"),
            "Weight (kg)": item.get("weight", 0),
            "Value": item.get("value", 0)
        })

    return pd.DataFrame(rows)


def show_algorithm_result(title, result, complexity):
    render_html(
        f"""
        <div class="algorithm-card">
            <div class="algorithm-label">OPTIMIZATION METHOD</div>
            <div class="algorithm-name">{safe_text(title)}</div>
            <div class="algorithm-description">
                Time Complexity: {safe_text(complexity)}
            </div>
        </div>
        """
    )

    col1, col2, col3 = st.columns(3, gap="large")

    with col1:
        metric_card(
            "Total Value",
            result.get("total_value", 0),
            "Optimized relief value"
        )

    with col2:
        metric_card(
            "Total Weight",
            f'{result.get("total_weight", 0)} kg',
            "Selected cargo weight"
        )

    with col3:
        metric_card(
            "Operations",
            f'{result.get("operation_count", 0):,}',
            "Algorithm operations"
        )

    themed_table(result_items_dataframe(result))


def load_benchmark_data():
    if not RESULTS_FILE.exists():
        return pd.DataFrame()

    try:
        return pd.read_csv(RESULTS_FILE)
    except (OSError, pd.errors.ParserError, UnicodeDecodeError):
        return pd.DataFrame()


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    render_html(
        """
        <div style="padding:14px 2px 25px 2px;">
            <img alt="" width="54" src="__EMBLEM__">
            <div style="font-family:Manrope,sans-serif;
                        font-size:25px;font-weight:800;color:white;">
                ReliefOps
            </div>
            <div style="font-size:10px;letter-spacing:1.7px;
                        font-weight:700;color:#AFC8E0;">
                FLOOD RELIEF MANAGEMENT
            </div>
        </div>
        <div style="height:1px;background:#31516D;margin-bottom:24px;"></div>
        <div style="font-size:10px;letter-spacing:1.5px;
                    font-weight:800;color:#8EACC8;margin-bottom:13px;">
            MAIN MENU
        </div>
        """.replace("__EMBLEM__", EMBLEM_URI)
    )

    pages = [
        "Dashboard",
        "Relief Inventory",
        "Algorithm Results",
        "Performance Analytics"
    ]

    page_icons = {
        "Dashboard": ":material/dashboard:",
        "Relief Inventory": ":material/inventory_2:",
        "Algorithm Results": ":material/local_shipping:",
        "Performance Analytics": ":material/monitoring:"
    }

    for page_name in pages:
        if st.button(
            page_name,
            icon=page_icons[page_name],
            key=f"nav_{page_name}",
            use_container_width=True
        ):
            st.session_state["page"] = page_name
            st.session_state["scroll_to_top"] = True
            st.rerun()

    active_key = "nav_" + st.session_state["page"].replace(" ", "-")
    st.markdown(
        f"""<style>
        [data-testid="stSidebar"] .st-key-{active_key} button {{
            background: #1D4ED8 !important;
            border-color: #60A5FA !important;
            box-shadow: inset 4px 0 0 #FBBF24;
        }}
        [data-testid="stSidebar"] .st-key-{active_key} button * {{
            color: #FFFFFF !important;
        }}
        </style>""",
        unsafe_allow_html=True
    )

    st.markdown("---")

    render_html(
        """
        <div style="font-size:10px;letter-spacing:1.5px;
                    font-weight:800;color:#8EACC8;margin-bottom:13px;">
            TRUCK SETTINGS
        </div>
        <div style="font-size:12px;color:#DCE8F5;margin-bottom:12px;">
            Maximum truck load capacity
        </div>
        """
    )

    st.number_input(
        "Capacity (kg)",
        min_value=1,
        max_value=10000,
        step=5,
        key="truck_capacity",
        label_visibility="collapsed"
    )

    st.markdown("---")

    render_html(
        """
        <div style="color:#8EACC8;font-size:10px;
                    margin-top:28px;line-height:1.9;">
            DESIGN & ANALYSIS OF ALGORITHMS<br>
            FLOOD RELIEF · LOGISTICS OPTIMIZATION
        </div>
        """
    )


# =========================================================
# SCROLL TO TOP AFTER PAGE NAVIGATION
# =========================================================

if st.session_state["scroll_to_top"]:

    # A new number each time makes the browser run the script again
    st.session_state["scroll_count"] = st.session_state.get("scroll_count", 0) + 1

    components.html(
        """
        <script>
        // navigation __COUNT__
        function scrollMainPageToTop() {
            const doc = window.parent.document;
            doc.querySelectorAll(
                '[data-testid="stMain"], [data-testid="stAppViewContainer"], '
                + '[data-testid="stMainBlockContainer"], section.main'
            ).forEach((el) => { el.scrollTop = 0; });
            doc.documentElement.scrollTop = 0;
            doc.body.scrollTop = 0;
        }
        [0, 50, 150, 350, 700].forEach(
            (delay) => setTimeout(scrollMainPageToTop, delay)
        );
        </script>
        """.replace("__COUNT__", str(st.session_state["scroll_count"])),
        height=1,
        scrolling=False
    )

    st.session_state["scroll_to_top"] = False


# =========================================================
# CURRENT DATA
# =========================================================

current_page = st.session_state["page"]
items = get_items()
capacity = int(st.session_state["truck_capacity"])

total_weight = calculate_total_weight()
total_value = calculate_total_value()

greedy_result, dp_result = get_algorithm_results()


# =========================================================
# DASHBOARD
# =========================================================

if current_page == "Dashboard":

    page_heading(
        "FLOOD RELIEF · LOGISTICS OPTIMIZATION",
        "Operations Dashboard",
        "Manage relief supplies and optimize truck loading for emergency response."
    )

    render_html(
        """
        <div class="hero">
            <div class="hero-content">
                <div class="hero-kicker">
                    EMERGENCY RELIEF OPTIMIZATION
                </div>
                <div class="hero-title">
                    Delivering Relief.<br>
                    Optimizing Every Load.
                </div>
                <div class="hero-description">
                    An intelligent truck loading system that helps allocate
                    essential relief supplies within limited transportation
                    capacity using algorithmic optimization.
                </div>
            </div>
            <img class="hero-emblem" alt="" src="__EMBLEM__">
        </div>
        """.replace("__EMBLEM__", EMBLEM_URI)
    )

    c1, c2, c3, c4 = st.columns(4, gap="large")

    with c1:
        metric_card(
            "Available Supplies",
            len(items),
            "Inventory items"
        )

    with c2:
        metric_card(
            "Total Inventory Weight",
            f"{total_weight} kg",
            "All available supplies"
        )

    with c3:
        metric_card(
            "Truck Capacity",
            f"{capacity} kg",
            "Maximum load limit"
        )

    with c4:
        metric_card(
            "Inventory Value",
            total_value,
            "Combined supply value"
        )

    section_heading(
        "Truck Loading Overview",
        "Current inventory weight compared with the available truck capacity."
    )

    used_weight = dp_result.get("total_weight", 0)
    capacity_percentage = (
        min(used_weight / capacity * 100, 100)
        if capacity > 0 else 0
    )

    render_html(
        f"""
        <div class="panel">
            <div class="panel-title">
                Optimized Truck Capacity
            </div>
            <div class="panel-subtitle">
                Dynamic Programming loading result
            </div>
            <div class="capacity-track">
                <div class="capacity-fill"
                     style="width:{capacity_percentage:.1f}%"></div>
            </div>
            <div class="capacity-info">
                <span>
                    {used_weight} kg loaded ({capacity_percentage:.1f}%)
                </span>
                <span>
                    {max(capacity - used_weight, 0)} kg remaining
                </span>
            </div>
        </div>
        """
    )

    left, right = st.columns([1.2, 0.8], gap="large")

    with left:
        section_heading(
            "Selected Relief Supplies",
            "Items selected by the Dynamic Programming algorithm."
        )

        themed_table(result_items_dataframe(dp_result))

    with right:
        section_heading(
            "Loading Summary",
            "Optimization outcome for the current truck capacity."
        )

        metric_card(
            "Selected Items",
            len(dp_result.get("selected_items", [])),
            "Items loaded into truck"
        )

        metric_card(
            "Remaining Capacity",
            f"{max(capacity - dp_result.get('total_weight', 0), 0)} kg",
            "Unused truck capacity"
        )

    section_heading(
        "Optimization Methods",
        "Compare the three algorithms used by ReliefOps."
    )

    a, b, c = st.columns(3, gap="large")

    with a:
        render_html(
            """
            <div class="algorithm-card">
                <div class="algorithm-label">GREEDY APPROACH</div>
                <div class="algorithm-name">Greedy Algorithm</div>
                <div class="algorithm-description">
                    Selects supplies based on their value-to-weight ratio.
                    It offers an efficient heuristic solution.
                    <br><br>
                    <b>Time Complexity:</b> O(n log n)
                </div>
            </div>
            """
        )

    with b:
        render_html(
            """
            <div class="algorithm-card">
                <div class="algorithm-label">OPTIMAL APPROACH</div>
                <div class="algorithm-name">Dynamic Programming</div>
                <div class="algorithm-description">
                    Evaluates combinations of supplies to find the
                    optimal 0/1 Knapsack solution.
                    <br><br>
                    <b>Time Complexity:</b> O(nW)
                </div>
            </div>
            """
        )

    with c:
        render_html(
            """
            <div class="algorithm-card">
                <div class="algorithm-label">EXACT BASELINE</div>
                <div class="algorithm-name">Brute Force</div>
                <div class="algorithm-description">
                    Checks every possible include/exclude combination
                    to find the exact optimal solution. Best suited
                    to small input sizes.
                    <br><br>
                    <b>Time Complexity:</b> O(2<sup>n</sup>)
                </div>
            </div>
            """
        )


# =========================================================
# RELIEF INVENTORY
# =========================================================

elif current_page == "Relief Inventory":

    page_heading(
        "SUPPLY MANAGEMENT",
        "Relief Inventory",
        "Manage available emergency supplies and their loading values."
    )

    c1, c2, c3 = st.columns(3, gap="large")

    with c1:
        metric_card(
            "Total Items",
            len(items),
            "Available supply categories"
        )

    with c2:
        metric_card(
            "Total Weight",
            f"{total_weight} kg",
            "Combined inventory weight"
        )

    with c3:
        metric_card(
            "Total Value",
            total_value,
            "Combined inventory value"
        )

    section_heading(
        "Available Relief Supplies",
        "All supplies currently available for truck loading."
    )

    st.caption("Double-click any cell to edit it, then press Save Changes.")

    if st.session_state.pop("inventory_saved", False):
        st.success("Inventory updated.")

    edited_df = st.data_editor(
        pd.DataFrame(items, columns=["name", "weight", "value"]),
        column_config={
            "name": st.column_config.TextColumn("Supply Item", required=True),
                        "weight": st.column_config.NumberColumn(
                "Weight (kg)", min_value=1, max_value=100000, step=1, required=True
            ),
            "value": st.column_config.NumberColumn(
                "Value", min_value=0, max_value=1000000, step=1, required=True
            ),
        },
        hide_index=True,
        num_rows="fixed",
        use_container_width=True,
        key=f"inventory_editor_{hash(str(items))}",
    )

    if st.button("Save Changes", key="save_inventory"):
        rows = edited_df.to_dict("records")
        names = [
            "" if pd.isna(row["name"]) else str(row["name"]).strip()
            for row in rows
        ]

        if not all(names):
            st.error("Every supply needs a name.")
        elif len({name.lower() for name in names}) != len(names):
            st.error("Supply names must be unique.")
        elif any(pd.isna(row["weight"]) or pd.isna(row["value"]) for row in rows):
            st.error("Every supply needs a weight and a value.")
        else:
            # Update in place so any other item fields are kept
            st.session_state["relief_items"] = [
                {**old, "name": name,
                 "weight": int(row["weight"]), "value": int(row["value"])}
                for old, row, name in zip(items, rows, names)
            ]
            st.session_state["inventory_saved"] = True
            st.rerun()

    section_heading(
        "Add New Supply",
        "Enter the details of a new relief supply item."
    )

    with st.form("add_supply_form", clear_on_submit=True):

        col1, col2, col3 = st.columns(3, gap="large")

        with col1:
            new_name = st.text_input(
                "Supply Name",
                placeholder="e.g. Emergency Tents"
            )

        with col2:
            new_weight = st.number_input(
                "Weight (kg)",
                min_value=1,
                max_value=100000,
                value=10,
                step=1
            )

        with col3:
            new_value = st.number_input(
                "Supply Value",
                min_value=0,
                max_value=1000000,
                value=50,
                step=5
            )

        submitted = st.form_submit_button(
            "Add Supply",
            use_container_width=True
        )

        if submitted:
            cleaned_name = new_name.strip()

            if not cleaned_name:
                st.error("Please enter a supply name.")

            elif any(
                item["name"].strip().lower() == cleaned_name.lower()
                for item in get_items()
            ):
                st.error("A supply with this name already exists.")

            else:
                get_items().append({
                    "name": cleaned_name,
                    "weight": int(new_weight),
                    "value": int(new_value)
                })

                st.success("Supply added successfully.")
                st.rerun()

    section_heading(
        "Remove Supply",
        "Remove an item that is no longer available."
    )

    if items:

        item_names = [item["name"] for item in items]

        selected_to_remove = st.selectbox(
            "Select supply to remove",
            item_names
        )

        if st.button("Remove Selected Supply"):
            st.session_state["relief_items"] = [
                item for item in get_items()
                if item["name"] != selected_to_remove
            ]

            st.success("Supply removed successfully.")
            st.rerun()

    else:
        st.info("There are no supplies to remove.")

    if st.button("Restore Default Inventory"):
        st.session_state["relief_items"] = [
            item.copy() for item in DEFAULT_ITEMS
        ]

        st.success("Default inventory restored.")
        st.rerun()


# =========================================================
# ALGORITHM RESULTS
# =========================================================

elif current_page == "Algorithm Results":

    page_heading(
        "ALGORITHM COMPARISON",
        "Optimization Results",
        "Compare Greedy, Dynamic Programming and Brute Force solutions for the current truck capacity."
    )

    c1, c2, c3 = st.columns(3, gap="large")

    with c1:
        metric_card(
            "Truck Capacity",
            f"{capacity} kg",
            "Maximum allowed load"
        )

    with c2:
        metric_card(
            "Available Supplies",
            len(items),
            "Total inventory items"
        )

    with c3:
        metric_card(
            "Inventory Value",
            total_value,
            "Total available value"
        )

    section_heading(
        "Greedy Algorithm",
        "A heuristic approach based on the value-to-weight ratio."
    )

    show_algorithm_result(
        "Greedy Algorithm",
        greedy_result,
        "O(n log n)"
    )

    st.markdown("---")

    section_heading(
        "Dynamic Programming",
        "An exact 0/1 Knapsack solution for the given capacity."
    )

    show_algorithm_result(
        "Dynamic Programming",
        dp_result,
        "O(nW)"
    )

    st.markdown("---")

    section_heading(
        "Brute Force Exact Baseline",
        "Exhaustively checks include/exclude choices. Practical only for small item counts."
    )

    # Intermediate states: the DP table and the traceback decisions
    with st.expander("Show DP table and traceback (intermediate states)"):
        if not items or len(items) > 30 or capacity > 200:
            st.info("The table is shown for 1 to 30 items and capacity up to 200 kg.")
        else:
            table = [[0] * (capacity + 1)]
            for item in items:
                prev = table[-1]
                table.append([
                    max(prev[c], item["value"] + prev[c - item["weight"]])
                    if item["weight"] <= c else prev[c]
                    for c in range(capacity + 1)
                ])
            st.caption("Rows: items considered so far. Columns: capacity in kg.")
            st.dataframe(pd.DataFrame(
                table,
                index=["0. No items"] + [f"{i}. {item['name']}" for i, item in enumerate(items, 1)],
                columns=[str(c) for c in range(capacity + 1)],
            ))

            c = capacity
            for i in range(len(items), 0, -1):
                item = items[i - 1]
                if table[i][c] != table[i - 1][c]:
                    st.write(f"Capacity {c} kg: take {item['name']}")
                    c -= item["weight"]
                else:
                    st.write(f"Capacity {c} kg: skip {item['name']}")

    brute_result = None
    if len(items) <= 16:
        brute_result = brute_force_loading(items, capacity)
        show_algorithm_result("Brute Force", brute_result, "O(2^n)")
        if brute_result["total_value"] == dp_result["total_value"]:
            st.success("Correctness check passed: Brute Force and Dynamic Programming agree on the optimal value.")
        else:
            st.error("Correctness check failed: the exact algorithms returned different values.")
    else:
        st.info(
            f"Brute Force is disabled for {len(items)} items because its running time grows exponentially. "
            "Use the small-instance automated validation instead."
        )

    st.markdown("---")

    section_heading(
        "Algorithm Comparison",
        "Compare the resulting value, weight and operation count."
    )

    comparison_df = pd.DataFrame([
        {
            "Algorithm": "Greedy",
            "Total Value": greedy_result.get("total_value", 0),
            "Total Weight (kg)": greedy_result.get("total_weight", 0),
            "Operations": greedy_result.get("operation_count", 0)
        },
        {
            "Algorithm": "Dynamic Programming",
            "Total Value": dp_result.get("total_value", 0),
            "Total Weight (kg)": dp_result.get("total_weight", 0),
            "Operations": dp_result.get("operation_count", 0)
        }
    ])

    if brute_result is not None:
        comparison_df = pd.concat(
            [
                comparison_df,
                pd.DataFrame([{
                    "Algorithm": "Brute Force",
                    "Total Value": brute_result.get("total_value", 0),
                    "Total Weight (kg)": brute_result.get("total_weight", 0),
                    "Operations": brute_result.get("operation_count", 0)
                }])
            ],
            ignore_index=True
        )

    themed_table(comparison_df)

    greedy_value = greedy_result.get("total_value", 0)
    dp_value = dp_result.get("total_value", 0)
    if greedy_value > 0:
        improvement = ((dp_value - greedy_value) / greedy_value) * 100
        difference_text = f"{improvement:+.2f}%"
    else:
        difference_text = "Not defined (Greedy value is zero)"

    if dp_value >= greedy_value:

        render_html(
            f"""
            <div class="panel outcome">
                <div class="panel-title">Optimization Outcome</div>
                <div class="panel-subtitle">
                    Dynamic Programming provides the optimal solution
                    for the current 0/1 Knapsack problem.
                </div>
                <div class="outcome-result">
                    <div class="outcome-label">DP value difference compared with Greedy</div>
                    <div class="outcome-value">{difference_text}</div>
                </div>
            </div>
            """
        )

    else:
        st.info(
            "The current Greedy result has a higher value for this input. "
            "Review the selected items and capacity."
        )


# =========================================================
# PERFORMANCE ANALYTICS
# =========================================================

elif current_page == "Performance Analytics":

    page_heading(
        "ALGORITHM PERFORMANCE",
        "Performance Analytics",
        "Analyze execution time, operation counts and solution values using benchmark data."
    )

    benchmark_df = load_benchmark_data()

    if benchmark_df.empty:

        st.warning(
            "Benchmark data was not found. Run the benchmark script "
            "to generate data/results/benchmark_results.csv."
        )

    else:

        required_columns = {
            "algorithm",
            "input_size",
            "execution_time_ms",
            "operation_count",
            "total_weight",
            "total_value"
        }

        missing_columns = required_columns - set(benchmark_df.columns)

        if missing_columns:

            st.error(
                "Benchmark CSV is missing required columns: "
                + ", ".join(sorted(missing_columns))
            )

        else:

            benchmark_df["algorithm"] = benchmark_df["algorithm"].astype(str)

            algorithm_options = sorted(
                benchmark_df["algorithm"].dropna().unique().tolist()
            )

            selected_algorithms = st.multiselect(
                "Select Algorithms",
                options=algorithm_options,
                default=algorithm_options
            )

            available_sizes = sorted(
                pd.to_numeric(
                    benchmark_df["input_size"],
                    errors="coerce"
                ).dropna().unique().tolist()
            )

            if available_sizes:

                selected_sizes = st.multiselect(
                    "Select Input Sizes",
                    options=available_sizes,
                    default=available_sizes
                )

            else:
                selected_sizes = []

            filtered_df = benchmark_df[
                benchmark_df["algorithm"].isin(selected_algorithms)
                & benchmark_df["input_size"].isin(selected_sizes)
            ].copy()

            if filtered_df.empty:

                st.info("No benchmark records match the selected filters.")

            else:

                metric1, metric2, metric3, metric4 = st.columns(
                    4,
                    gap="large"
                )

                with metric1:
                    metric_card(
                        "Benchmark Records",
                        len(filtered_df),
                        "Filtered measurements"
                    )

                with metric2:
                    metric_card(
                        "Algorithms",
                        filtered_df["algorithm"].nunique(),
                        "Compared methods"
                    )

                with metric3:
                    metric_card(
                        "Average Execution",
                        f'{filtered_df["execution_time_ms"].mean():.4f} ms',
                        "Across selected records"
                    )

                with metric4:
                    metric_card(
                        "Maximum Input Size",
                        int(filtered_df["input_size"].max()),
                        "Items tested"
                    )

                section_heading(
                    "Benchmark Results",
                    "Raw performance measurements generated by the benchmark script."
                )

                themed_table(filtered_df)

                section_heading(
                    "Execution Time Comparison",
                    "Execution time in milliseconds against input size."
                )

                execution_chart = (
                    filtered_df
                    .pivot_table(
                        index="input_size",
                        columns="algorithm",
                        values="execution_time_ms",
                        aggfunc="median"
                    )
                    .sort_index()
                )

                st.line_chart(
                    execution_chart,
                    color=algorithm_chart_colors(execution_chart.columns),
                    use_container_width=True
                )

                section_heading(
                    "Operation Count Comparison",
                    "Number of operations performed by each algorithm."
                )

                operations_chart = (
                    filtered_df
                    .pivot_table(
                        index="input_size",
                        columns="algorithm",
                        values="operation_count",
                        aggfunc="median"
                    )
                    .sort_index()
                )

                st.line_chart(
                    operations_chart,
                    color=algorithm_chart_colors(operations_chart.columns),
                    use_container_width=True
                )

                section_heading(
                    "Solution Value Comparison",
                    "Total value achieved by each algorithm."
                )

                value_chart = (
                    filtered_df
                    .pivot_table(
                        index="input_size",
                        columns="algorithm",
                        values="total_value",
                        aggfunc="median"
                    )
                    .sort_index()
                )

                st.line_chart(
                    value_chart,
                    color=algorithm_chart_colors(value_chart.columns),
                    use_container_width=True
                )

                section_heading(
                    "Benchmark Visualizations",
                    "Saved visual reports generated by the analysis module."
                )

                graph_files = [
                    (
                        "Execution Time",
                        "execution-time-comparison.png",
                        "execution_time.png"
                    ),
                    (
                        "Operation Counts",
                        "operation-count-comparison.png",
                        "operation_counts.png"
                    ),
                    (
                        "Solution Value",
                        "solution-value-comparison.png",
                        "solution_value.png"
                    )
                ]

                for graph_title, comparison_filename, original_filename in graph_files:

                    graph_path = ASSETS_DIR / comparison_filename

                    # Fall back to the original graph if a comparison graph
                    # has not been generated yet.
                    if not graph_path.exists():
                        graph_path = ASSETS_DIR / original_filename

                    if graph_path.exists():

                        with st.expander(
                            graph_title,
                            expanded=False
                        ):

                            st.image(
                                str(graph_path),
                                use_container_width=True
                            )

                csv_data = filtered_df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    label="Download Filtered Benchmark Data",
                    data=csv_data,
                    file_name="reliefops_benchmark_results.csv",
                    mime="text/csv",
                    use_container_width=True
                )


# =========================================================
# FOOTER
# =========================================================

render_html(
    """
    <div class="footer">
        <b style="color:#102A43;">ReliefOps</b>
        &nbsp; | &nbsp; Flood Relief Management System
        <br>
        Design & Analysis of Algorithms · Emergency Logistics Optimization
    </div>
    """
)
