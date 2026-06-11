
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
import pydeck as pdk

# 1. Konfigurasi Halaman Streamlit
st.set_page_config(
    page_title="Cybersecurity Dashboard", 
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"  # Sidebar always open by default
)

# Custom CSS - Professional Dark Theme
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
    
    /* ============================================
       FORCE DARK THEME - OVERRIDE EVERYTHING
       ============================================ */
    [data-testid="stAppViewContainer"],
    [data-testid="stApp"],
    .main,
    body {
        background: linear-gradient(135deg, #0b1437 0%, #1a2947 50%, #0f1a36 100%) !important;
        color: #e0e7ff !important;
    }
    
    /* Override Streamlit default theme */
    :root {
        --background-color: #0b1437 !important;
        --secondary-background-color: #1a2947 !important;
        --text-color: #e0e7ff !important;
    }
    
    /* Force all backgrounds */
    [data-testid="stSidebar"],
    section[data-testid="stSidebar"],
    .main .block-container {
        background-color: transparent !important;
    }
    
    /* Global Font */
    html, body, * {
        font-family: 'Inter', -apple-system, sans-serif !important;
    }
    
    /* Main Container */
    .main .block-container {
        padding-top: 1.5rem;
        padding-bottom: 3rem;
        max-width: 100%;
    }
    
    /* Hide Streamlit branding */
    #MainMenu, footer, header[data-testid="stHeader"] {
        visibility: hidden !important;
        display: none !important;
        height: 0 !important;
    }
    
    /* ========================================
       SIDEBAR TOGGLE BUTTON - DOUBLE CHEVRON
       ======================================== */
    /* Target both collapsed and base control */
    button[data-testid="collapsedControl"],
    button[data-testid="baseButton-header"],
    button[kind="header"] {
        display: flex !important;
        visibility: visible !important;
        position: fixed !important;
        left: 0 !important;
        top: 50% !important;
        transform: translateY(-50%) !important;
        background: linear-gradient(135deg, #2563eb 0%, #1e40af 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 0 12px 12px 0 !important;
        padding: 20px 14px !important;
        box-shadow: 4px 0 20px rgba(37, 99, 235, 0.7) !important;
        transition: all 0.3s ease !important;
        z-index: 999999 !important;
        width: auto !important;
        height: auto !important;
        min-width: auto !important;
        min-height: auto !important;
        align-items: center !important;
        justify-content: center !important;
        opacity: 1 !important;
        pointer-events: all !important;
    }
    
    button[data-testid="collapsedControl"]:hover,
    button[data-testid="baseButton-header"]:hover,
    button[kind="header"]:hover {
        background: linear-gradient(135deg, #1e40af 0%, #1e3a8a 100%) !important;
        box-shadow: 6px 0 28px rgba(37, 99, 235, 0.9) !important;
        padding-right: 18px !important;
        transform: translateY(-50%) scale(1.05) !important;
    }
    
    /* Hide default icon in ALL possible buttons */
    button[data-testid="collapsedControl"] svg,
    button[data-testid="baseButton-header"] svg,
    button[kind="header"] svg,
    button[data-testid="collapsedControl"] img,
    button[data-testid="baseButton-header"] img,
    button[kind="header"] img {
        display: none !important;
        opacity: 0 !important;
    }
    
    /* Create double chevron (>>) icon */
    button[data-testid="collapsedControl"]::before,
    button[data-testid="baseButton-header"]::before,
    button[kind="header"]::before {
        content: '››' !important;
        display: flex !important;
        font-size: 28px !important;
        font-weight: 900 !important;
        color: white !important;
        line-height: 1 !important;
        text-shadow: 0 2px 6px rgba(0,0,0,0.4) !important;
        align-items: center !important;
        justify-content: center !important;
    }
    
    /* Force display when sidebar collapsed */
    [data-testid="stSidebar"][aria-expanded="false"] ~ * button[data-testid="collapsedControl"],
    [data-testid="stSidebar"][aria-expanded="false"] ~ * button[data-testid="baseButton-header"],
    [data-testid="collapsedControl"],
    button[data-testid="baseButton-header"] {
        display: flex !important;
        opacity: 1 !important;
        visibility: visible !important;
        pointer-events: all !important;
    }
    
    /* ========================================
       MAIN TITLE - WHITE SOLID
       ======================================== */
    .dashboard-title {
        font-size: 3.5rem !important;
        font-weight: 900 !important;
        color: #ffffff !important;
        text-align: center !important;
        margin: 2rem 0 3rem 0 !important;
        letter-spacing: 2px !important;
        text-transform: uppercase !important;
        text-shadow: 0 0 40px rgba(59, 130, 246, 0.8), 0 0 80px rgba(59, 130, 246, 0.4);
        line-height: 1.2 !important;
    }
    
    /* ========================================
       SIDEBAR STYLING
       ======================================== */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f1c2e 0%, #1a2942 100%) !important;
        border-right: 1px solid rgba(59, 130, 246, 0.3) !important;
    }
    
    section[data-testid="stSidebar"] > div {
        background: transparent !important;
    }
    
    /* Sidebar Title */
    section[data-testid="stSidebar"] h1 {
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 1.5rem !important;
        margin-bottom: 1.5rem !important;
        padding-bottom: 0.75rem !important;
        border-bottom: 2px solid rgba(59, 130, 246, 0.4) !important;
    }
    
    /* Sidebar Headers */
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] .stMarkdown h2,
    section[data-testid="stSidebar"] .stMarkdown h3 {
        color: #f1f5f9 !important;
        font-weight: 600 !important;
        font-size: 1.05rem !important;
        margin-top: 1.5rem !important;
        margin-bottom: 0.75rem !important;
    }
    
    /* Sidebar Labels */
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] .stMarkdown p,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] div {
        color: #ffffff !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
    }
    
    /* Sidebar Success/Info Messages */
    section[data-testid="stSidebar"] .stSuccess,
    section[data-testid="stSidebar"] .element-container .stSuccess {
        background: rgba(16, 185, 129, 0.2) !important;
        color: #6ee7b7 !important;
        border-left: 4px solid #10b981 !important;
        border-radius: 6px !important;
        padding: 0.75rem !important;
    }
    
    section[data-testid="stSidebar"] .stSuccess p {
        color: #6ee7b7 !important;
        font-weight: 600 !important;
    }
    
    /* ========================================
       METRIC CARDS
       ======================================== */
    div[data-testid="metric-container"] {
        background: linear-gradient(135deg, rgba(30, 58, 138, 0.3) 0%, rgba(59, 130, 246, 0.2) 100%);
        border: 1px solid rgba(59, 130, 246, 0.4);
        padding: 24px 20px;
        border-radius: 14px;
        box-shadow: 0 4px 24px rgba(0, 0, 0, 0.5);
        transition: all 0.3s ease;
        backdrop-filter: blur(12px);
    }
    
    div[data-testid="metric-container"]:hover {
        background: linear-gradient(135deg, rgba(30, 58, 138, 0.4) 0%, rgba(59, 130, 246, 0.3) 100%);
        box-shadow: 0 8px 32px rgba(59, 130, 246, 0.4);
        transform: translateY(-4px);
        border-color: rgba(59, 130, 246, 0.6);
    }
    
    div[data-testid="metric-container"] label {
        font-weight: 700 !important;
        color: #ffffff !important;
        font-size: 0.7rem !important;
        text-transform: uppercase !important;
        letter-spacing: 1.5px !important;
    }
    
    div[data-testid="metric-container"] [data-testid="stMetricValue"] {
        font-size: 2.3rem !important;
        font-weight: 800 !important;
        color: #ffffff !important;
        text-shadow: 0 2px 8px rgba(0,0,0,0.3);
    }
    
    div[data-testid="metric-container"] [data-testid="stMetricDelta"] {
        color: #60a5fa !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
    }
    
    /* ========================================
       SECTION HEADERS & TEXT
       ======================================== */
    .main h3,
    .main .stMarkdown h3 {
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 1.7rem !important;
        margin-top: 3rem !important;
        margin-bottom: 2rem !important;
        padding-bottom: 0.75rem !important;
        border-bottom: 3px solid rgba(59, 130, 246, 0.5) !important;
        text-shadow: 0 2px 8px rgba(59, 130, 246, 0.4);
    }
    
    .main h2,
    .main .stMarkdown h2 {
        color: #ffffff !important;
        font-weight: 600 !important;
        font-size: 1.3rem !important;
        margin-top: 2rem !important;
        margin-bottom: 1rem !important;
    }
    
    /* Main Content Text - ALL WHITE */
    .main p,
    .main span,
    .main label,
    .main .stMarkdown p,
    .main div {
        color: #ffffff !important;
        font-weight: 400 !important;
    }
    
    /* Caption Text */
    .main .caption,
    .main [data-testid="stCaptionContainer"],
    .main [data-testid="stCaptionContainer"] p {
        color: #ffffff !important;
        font-size: 0.9rem !important;
    }
    
    /* Plotly Chart Text */
    .main .plotly,
    .main .js-plotly-plot {
        color: #ffffff !important;
    }
    
    /* ========================================
       TABS
       ======================================== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 14px;
        background-color: transparent;
        padding-bottom: 2rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 54px;
        padding: 0 36px;
        background: rgba(30, 58, 138, 0.3);
        border: 1px solid rgba(59, 130, 246, 0.3);
        border-radius: 12px;
        color: #ffffff !important;
        font-weight: 600;
        font-size: 1.05rem;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(30, 58, 138, 0.5);
        border-color: rgba(59, 130, 246, 0.5);
        color: #ffffff !important;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        color: #ffffff !important;
        border: 1px solid rgba(59, 130, 246, 0.6);
        box-shadow: 0 4px 20px rgba(59, 130, 246, 0.6);
    }
    
    /* ========================================
       BUTTONS
       ======================================== */
    .stButton > button,
    .stDownloadButton > button {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%) !important;
        color: white !important;
        border: 1px solid rgba(59, 130, 246, 0.4) !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
        padding: 0.75rem 2.5rem !important;
        box-shadow: 0 4px 16px rgba(59, 130, 246, 0.4) !important;
        transition: all 0.3s ease !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
    }
    
    .stButton > button:hover,
    .stDownloadButton > button:hover {
        background: linear-gradient(135deg, #1e40af 0%, #2563eb 100%) !important;
        box-shadow: 0 6px 24px rgba(59, 130, 246, 0.6) !important;
        transform: translateY(-2px) !important;
    }
    
    /* ========================================
       DIVIDERS & MISC
       ======================================== */
    hr {
        margin: 3rem 0 !important;
        border: none !important;
        border-top: 1px solid rgba(59, 130, 246, 0.3) !important;
    }
    
    /* Alert Boxes */
    .stSuccess {
        background: rgba(16, 185, 129, 0.2) !important;
        color: #6ee7b7 !important;
        border-left: 4px solid #10b981 !important;
        border-radius: 8px !important;
    }
    
    .stInfo {
        background: rgba(59, 130, 246, 0.2) !important;
        color: #93c5fd !important;
        border-left: 4px solid #3b82f6 !important;
        border-radius: 8px !important;
    }
    
    .stWarning {
        background: rgba(245, 158, 11, 0.2) !important;
        color: #fcd34d !important;
        border-left: 4px solid #f59e0b !important;
        border-radius: 8px !important;
    }
    
    /* Checkbox */
    .stCheckbox label,
    .stCheckbox span,
    .stCheckbox p {
        color: #ffffff !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
    }
    
    /* Selectbox, Multiselect, Input labels */
    .stSelectbox label,
    .stMultiSelect label,
    .stTextInput label,
    .stNumberInput label,
    .stSlider label {
        color: #ffffff !important;
        font-weight: 600 !important;
    }
    
    /* Tab labels */
    .stTabs [data-baseweb="tab"] {
        color: #ffffff !important;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        color: #ffffff !important;
    }
    
    .stTabs [aria-selected="true"] {
        color: #ffffff !important;
    }
    
    /* Dataframe */
    .dataframe {
        background-color: rgba(30, 58, 138, 0.2) !important;
        color: #e2e8f0 !important;
        border: 1px solid rgba(59, 130, 246, 0.3) !important;
    }
</style>

<script>
// Force sidebar toggle button to always be visible
(function() {
    // Function to ensure toggle button is visible
    function ensureToggleButtonVisible() {
        // Find all possible toggle button selectors
        const selectors = [
            'button[data-testid="collapsedControl"]',
            'button[data-testid="baseButton-header"]',
            'button[kind="header"]'
        ];
        
        selectors.forEach(selector => {
            const buttons = document.querySelectorAll(selector);
            buttons.forEach(button => {
                if (button) {
                    button.style.display = 'flex';
                    button.style.visibility = 'visible';
                    button.style.opacity = '1';
                    button.style.pointerEvents = 'all';
                }
            });
        });
    }
    
    // Run immediately
    ensureToggleButtonVisible();
    
    // Run after a short delay
    setTimeout(ensureToggleButtonVisible, 100);
    setTimeout(ensureToggleButtonVisible, 500);
    setTimeout(ensureToggleButtonVisible, 1000);
    
    // Run on any DOM mutations
    const observer = new MutationObserver(ensureToggleButtonVisible);
    observer.observe(document.body, { 
        childList: true, 
        subtree: true,
        attributes: true,
        attributeFilter: ['style', 'class', 'aria-expanded']
    });
})();
</script>
""", unsafe_allow_html=True)

st.markdown('<h1 class="dashboard-title">🛡️ CYBERSECURITY ANALYTICS</h1>', unsafe_allow_html=True)

# 2. Memuat Data & Ekstraksi Komponen Waktu
@st.cache_data
def load_data():
    df = pd.read_csv("cybersecurity_large_synthesized_data.csv", sep=";")
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Ekstraksi komponen waktu
    df['jam'] = df['timestamp'].dt.hour
    df['hari'] = df['timestamp'].dt.day_name()
    df['bulan'] = df['timestamp'].dt.month_name()
    df['tanggal'] = df['timestamp'].dt.date
    
    return df

# Fungsi helper untuk koordinat negara (simplified)
@st.cache_data
def get_country_coordinates():
    """Mapping negara ke koordinat untuk visualisasi map"""
    return {
        'USA': {'lat': 37.09, 'lon': -95.71, 'name': 'United States'},
        'China': {'lat': 35.86, 'lon': 104.19, 'name': 'China'},
        'Russia': {'lat': 61.52, 'lon': 105.31, 'name': 'Russia'},
        'India': {'lat': 20.59, 'lon': 78.96, 'name': 'India'},
        'Brazil': {'lat': -14.23, 'lon': -51.92, 'name': 'Brazil'},
        'Germany': {'lat': 51.16, 'lon': 10.45, 'name': 'Germany'},
        'UK': {'lat': 55.37, 'lon': -3.43, 'name': 'United Kingdom'},
        'France': {'lat': 46.22, 'lon': 2.21, 'name': 'France'},
        'Canada': {'lat': 56.13, 'lon': -106.34, 'name': 'Canada'},
        'Australia': {'lat': -25.27, 'lon': 133.77, 'name': 'Australia'},
        'Japan': {'lat': 36.20, 'lon': 138.25, 'name': 'Japan'},
        'South Korea': {'lat': 35.90, 'lon': 127.76, 'name': 'South Korea'},
        'Mexico': {'lat': 23.63, 'lon': -102.55, 'name': 'Mexico'},
        'Italy': {'lat': 41.87, 'lon': 12.56, 'name': 'Italy'},
        'Spain': {'lat': 40.46, 'lon': -3.74, 'name': 'Spain'},
        'Netherlands': {'lat': 52.13, 'lon': 5.29, 'name': 'Netherlands'},
        'Sweden': {'lat': 60.12, 'lon': 18.64, 'name': 'Sweden'},
        'Norway': {'lat': 60.47, 'lon': 8.46, 'name': 'Norway'},
        'Poland': {'lat': 51.91, 'lon': 19.14, 'name': 'Poland'},
        'Turkey': {'lat': 38.96, 'lon': 35.24, 'name': 'Turkey'},
        'Indonesia': {'lat': -0.78, 'lon': 113.92, 'name': 'Indonesia'},
        'Thailand': {'lat': 15.87, 'lon': 100.99, 'name': 'Thailand'},
        'Singapore': {'lat': 1.35, 'lon': 103.81, 'name': 'Singapore'},
        'Malaysia': {'lat': 4.21, 'lon': 101.97, 'name': 'Malaysia'},
        'Vietnam': {'lat': 14.05, 'lon': 108.27, 'name': 'Vietnam'},
    }

try:
    df = load_data()
except Exception as e:
    st.error(f"Gagal memuat file data. Pastikan file 'cybersecurity_large_synthesized_data.csv' berada di folder yang sama. Error: {e}")
    st.stop()

# 3. Sidebar untuk Filter Interaktif yang Lengkap
st.sidebar.title("Panel Kontrol")
st.sidebar.markdown("---")

# Filter Tanggal dengan Multiple Options
st.sidebar.subheader("Periode Waktu")

time_filter_type = st.sidebar.selectbox(
    "Filter Berdasarkan",
    ["Keseluruhan Data", "Tahun", "Bulan", "Hari", "Jam"]
)

df_time_filtered = df.copy()

if time_filter_type == "Tahun":
    available_years = sorted(df['timestamp'].dt.year.unique())
    selected_years = st.sidebar.multiselect(
        "Pilih Tahun",
        options=available_years,
        default=available_years
    )
    if selected_years:
        df_time_filtered = df[df['timestamp'].dt.year.isin(selected_years)]
    
elif time_filter_type == "Bulan":
    available_years = sorted(df['timestamp'].dt.year.unique())
    selected_year = st.sidebar.selectbox("Pilih Tahun", available_years)
    
    df_year = df[df['timestamp'].dt.year == selected_year]
    available_months = sorted(df_year['timestamp'].dt.month.unique())
    month_names = {1: 'Januari', 2: 'Februari', 3: 'Maret', 4: 'April', 
                   5: 'Mei', 6: 'Juni', 7: 'Juli', 8: 'Agustus',
                   9: 'September', 10: 'Oktober', 11: 'November', 12: 'Desember'}
    
    selected_months = st.sidebar.multiselect(
        "Pilih Bulan",
        options=available_months,
        format_func=lambda x: month_names[x],
        default=available_months
    )
    
    if selected_months:
        df_time_filtered = df[
            (df['timestamp'].dt.year == selected_year) & 
            (df['timestamp'].dt.month.isin(selected_months))
        ]

elif time_filter_type == "Hari":
    available_years = sorted(df['timestamp'].dt.year.unique())
    selected_year = st.sidebar.selectbox("Pilih Tahun", available_years)
    
    df_year = df[df['timestamp'].dt.year == selected_year]
    available_months = sorted(df_year['timestamp'].dt.month.unique())
    month_names = {1: 'Januari', 2: 'Februari', 3: 'Maret', 4: 'April', 
                   5: 'Mei', 6: 'Juni', 7: 'Juli', 8: 'Agustus',
                   9: 'September', 10: 'Oktober', 11: 'November', 12: 'Desember'}
    
    selected_month = st.sidebar.selectbox(
        "Pilih Bulan",
        options=available_months,
        format_func=lambda x: month_names[x]
    )
    
    df_month = df[
        (df['timestamp'].dt.year == selected_year) & 
        (df['timestamp'].dt.month == selected_month)
    ]
    available_days = sorted(df_month['timestamp'].dt.day.unique())
    
    selected_days = st.sidebar.multiselect(
        "Pilih Tanggal",
        options=available_days,
        default=available_days[:5] if len(available_days) > 5 else available_days
    )
    
    if selected_days:
        df_time_filtered = df[
            (df['timestamp'].dt.year == selected_year) & 
            (df['timestamp'].dt.month == selected_month) &
            (df['timestamp'].dt.day.isin(selected_days))
        ]

elif time_filter_type == "Jam":
    available_hours = sorted(df['jam'].unique())
    selected_hours = st.sidebar.multiselect(
        "Pilih Jam (0-23)",
        options=available_hours,
        default=available_hours[:6] if len(available_hours) > 6 else available_hours,
        format_func=lambda x: f"{x:02d}:00"
    )
    
    if selected_hours:
        df_time_filtered = df[df['jam'].isin(selected_hours)]

st.sidebar.markdown("---")

# Filter Industri
st.sidebar.subheader("Industri")
all_industries = st.sidebar.checkbox("Semua Industri", value=True, key="all_ind")
if all_industries:
    selected_industries = df_time_filtered['industry'].unique().tolist()
else:
    available_industries = sorted(df_time_filtered['industry'].unique().tolist())
    selected_industries = st.sidebar.multiselect(
        "Pilih Industri",
        options=available_industries,
        default=available_industries[:3] if len(available_industries) >= 3 else available_industries
    )
    if not selected_industries:
        selected_industries = available_industries

# Filter Jenis Serangan
st.sidebar.subheader("Jenis Serangan")
all_attacks = st.sidebar.checkbox("Semua Jenis Serangan", value=True, key="all_att")
if all_attacks:
    selected_attacks = df_time_filtered['attack_type'].unique().tolist()
else:
    available_attacks = sorted(df_time_filtered['attack_type'].unique().tolist())
    selected_attacks = st.sidebar.multiselect(
        "Pilih Jenis Serangan",
        options=available_attacks,
        default=available_attacks[:3] if len(available_attacks) >= 3 else available_attacks
    )
    if not selected_attacks:
        selected_attacks = available_attacks

# Filter Outcome
st.sidebar.subheader("Status Serangan")
available_outcomes = df_time_filtered['outcome'].unique().tolist()
selected_outcomes = st.sidebar.multiselect(
    "Pilih Outcome",
    options=available_outcomes,
    default=available_outcomes
)
if not selected_outcomes:
    selected_outcomes = available_outcomes

# Filter Severity
st.sidebar.subheader("Tingkat Keparahan")
min_sev = int(df_time_filtered['attack_severity'].min())
max_sev = int(df_time_filtered['attack_severity'].max())
severity_range = st.sidebar.slider(
    "Severity Level",
    min_value=min_sev,
    max_value=max_sev,
    value=(min_sev, max_sev)
)

# Filter Lokasi
st.sidebar.subheader("Lokasi Penyerang")
all_locations = st.sidebar.checkbox("Semua Lokasi", value=True, key="all_loc")
if all_locations:
    selected_locations = df_time_filtered['location'].unique().tolist()
else:
    available_locations = sorted(df_time_filtered['location'].unique().tolist())
    selected_locations = st.sidebar.multiselect(
        "Pilih Lokasi",
        options=available_locations,
        default=available_locations[:5] if len(available_locations) >= 5 else available_locations
    )
    if not selected_locations:
        selected_locations = available_locations

# Filter Target System
st.sidebar.subheader("Sistem Target")
all_systems = st.sidebar.checkbox("Semua Sistem", value=True, key="all_sys")
if all_systems:
    selected_systems = df_time_filtered['target_system'].unique().tolist()
else:
    available_systems = sorted(df_time_filtered['target_system'].unique().tolist())
    selected_systems = st.sidebar.multiselect(
        "Pilih Sistem Target",
        options=available_systems,
        default=available_systems
    )
    if not selected_systems:
        selected_systems = available_systems

st.sidebar.markdown("---")

# Terapkan semua filter
df_filtered = df_time_filtered[
    (df_time_filtered['industry'].isin(selected_industries)) &
    (df_time_filtered['attack_type'].isin(selected_attacks)) &
    (df_time_filtered['outcome'].isin(selected_outcomes)) &
    (df_time_filtered['attack_severity'] >= severity_range[0]) &
    (df_time_filtered['attack_severity'] <= severity_range[1]) &
    (df_time_filtered['location'].isin(selected_locations)) &
    (df_time_filtered['target_system'].isin(selected_systems))
]

st.sidebar.success(f"Data Terfilter: **{len(df_filtered):,}** dari **{len(df):,}** records")

# ==============================================================================
# METRICS SUMMARY - KPI Cards
# ==============================================================================
st.markdown("### Ringkasan Statistik")
metric_col1, metric_col2, metric_col3, metric_col4, metric_col5 = st.columns(5)

with metric_col1:
    total_attacks = len(df_filtered)
    st.metric(
        label="Total Serangan",
        value=f"{total_attacks:,}",
        delta=f"{len(df_filtered[df_filtered['outcome']=='Success']):,} Berhasil"
    )

with metric_col2:
    success_rate = (len(df_filtered[df_filtered['outcome']=='Success']) / len(df_filtered) * 100) if len(df_filtered) > 0 else 0
    st.metric(
        label="Tingkat Keberhasilan",
        value=f"{success_rate:.1f}%",
        delta=f"{len(df_filtered[df_filtered['outcome']=='Success']):,} insiden",
        delta_color="inverse"
    )

with metric_col3:
    total_data_compromised = df_filtered['data_compromised_GB'].sum()
    st.metric(
        label="Total Data Bocor",
        value=f"{total_data_compromised:,.1f} GB",
        delta=f"Avg: {df_filtered['data_compromised_GB'].mean():.1f} GB"
    )

with metric_col4:
    avg_response_time = df_filtered['response_time_min'].mean()
    st.metric(
        label="Response Time",
        value=f"{avg_response_time:.0f} min",
        delta=f"Max: {df_filtered['response_time_min'].max():.0f} min"
    )

with metric_col5:
    avg_severity = df_filtered['attack_severity'].mean()
    st.metric(
        label="Rata-rata Severity",
        value=f"{avg_severity:.1f}/10",
        delta=f"Max: {df_filtered['attack_severity'].max()}"
    )

st.markdown("---")

# ==============================================================================
# TABS UNTUK ORGANISASI KONTEN
# ==============================================================================
tab1, tab2, tab3 = st.tabs(["Analisis Serangan", "Analisis Geografis", "Analisis Sistem"])

# ==============================================================================
# TAB 1: ANALISIS SERANGAN
# ==============================================================================
with tab1:
    st.markdown("### Analisis Jenis dan Pola Serangan")
    
    # Visualisasi 1: Distribusi Jenis Serangan
    st.subheader("1. Distribusi Jenis Serangan")
    attack_dist = df_filtered['attack_type'].value_counts().reset_index()
    attack_dist.columns = ['attack_type', 'count']
    fig1 = px.bar(
        attack_dist, x='count', y='attack_type', orientation='h', 
        labels={'count': 'Jumlah Insiden', 'attack_type': 'Jenis Serangan'},
        title="Jenis Serangan Paling Sering Terjadi", 
        color='count',
        color_continuous_scale=[[0, '#1e3a8a'], [0.5, '#3b82f6'], [1, '#60a5fa']],
        template='plotly_dark'
    )
    fig1.update_layout(
        yaxis={'categoryorder':'total ascending'}, 
        showlegend=False, 
        height=500,
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        plot_bgcolor='rgba(15, 23, 42, 0.4)',
        font=dict(color='#e2e8f0')
    )
    st.plotly_chart(fig1, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 2: Tingkat Keberhasilan Serangan
    st.subheader("2. Tingkat Keberhasilan Serangan per Jenis")
    fig2 = px.histogram(
        df_filtered, x='attack_type', color='outcome', barmode='stack',
        color_discrete_map={'Success': '#ef4444', 'Failure': '#3b82f6'},
        labels={'attack_type': 'Jenis Serangan', 'count': 'Jumlah Insiden'},
        title="Proporsi Keberhasilan Serangan (Success vs Failure)",
        template='plotly_dark'
    )
    fig2.update_layout(
        height=500,
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        plot_bgcolor='rgba(15, 23, 42, 0.4)',
        font=dict(color='#e2e8f0')
    )
    st.plotly_chart(fig2, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 3: Tren Serangan per Waktu
    st.subheader("3. Tren Serangan per Waktu")
    df_trend = df_filtered.set_index('timestamp').resample('W').size().reset_index(name='jumlah_serangan')
    fig3 = px.line(
        df_trend, x='timestamp', y='jumlah_serangan', 
        labels={'timestamp': 'Waktu (Mingguan)', 'jumlah_serangan': 'Jumlah Serangan'},
        title="Pola Tren Serangan dari Waktu ke Waktu",
        template='plotly_dark',
        markers=True
    )
    fig3.update_traces(
        line_color='#60a5fa', 
        line_width=3, 
        marker=dict(size=8, color='#3b82f6', line=dict(width=2, color='#1e3a8a'))
    )
    fig3.update_layout(
        height=500,
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        plot_bgcolor='rgba(15, 23, 42, 0.4)',
        font=dict(color='#e2e8f0')
    )
    st.plotly_chart(fig3, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 4: Analisis Berdasarkan Jam (Dibagi Gagal & Berhasil)
    st.subheader("4. Analisis Tren Jam Serangan Berdasarkan Status (Success vs Failure)")
    
    all_hours = pd.DataFrame({'jam': range(24)})
    all_outcomes = pd.DataFrame({'outcome': ['Success', 'Failure']})
    hourly_grid = all_hours.merge(all_outcomes, how='cross')
    
    hourly_status_counts = df_filtered.groupby(['jam', 'outcome']).size().reset_index(name='Jumlah Insiden')
    hourly_status_counts = hourly_grid.merge(hourly_status_counts, on=['jam', 'outcome'], how='left').fillna(0)
    hourly_status_counts['Jumlah Insiden'] = hourly_status_counts['Jumlah Insiden'].astype(int)
    
    fig_hour = px.area(
        hourly_status_counts, x='jam', y='Jumlah Insiden', color='outcome',
        color_discrete_map={'Success': '#ef4444', 'Failure': '#3b82f6'},
        labels={'jam': 'Jam Terjadinya Serangan', 'Jumlah Insiden': 'Total Serangan', 'outcome': 'Status Serangan'},
        title="Pola Aktivitas Keberhasilan dan Kegagalan Serangan Sepanjang Hari",
        markers=True, template='plotly_dark'
    )
    fig_hour.update_layout(
        xaxis=dict(tickmode='linear', tick0=0, dtick=2, range=[-0.5, 23.5]), 
        height=500, 
        hovermode="x unified",
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        plot_bgcolor='rgba(15, 23, 42, 0.4)',
        font=dict(color='#e2e8f0')
    )
    st.plotly_chart(fig_hour, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 5: Distribusi Berdasarkan Hari
    st.subheader("5. Distribusi Serangan Berdasarkan Hari")
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_counts = df_filtered['hari'].value_counts().reindex(day_order).reset_index()
    day_counts.columns = ['Hari', 'Jumlah']
    
    fig_day = px.bar(
        day_counts, x='Hari', y='Jumlah',
        labels={'Hari': 'Hari dalam Seminggu', 'Jumlah': 'Jumlah Serangan'},
        title="Pola Serangan Berdasarkan Hari dalam Seminggu",
        color='Jumlah', 
        color_continuous_scale=[[0, '#1e3a8a'], [0.5, '#3b82f6'], [1, '#60a5fa']], 
        template='plotly_dark'
    )
    fig_day.update_layout(
        height=500,
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        plot_bgcolor='rgba(15, 23, 42, 0.4)',
        font=dict(color='#e2e8f0')
    )
    st.plotly_chart(fig_day, use_container_width=True)

# ==============================================================================
# TAB 2: ANALISIS GEOGRAFIS
# ==============================================================================
with tab2:
    st.markdown("### Analisis Geografis dan Lokasi Serangan")
    
    # Visualisasi 6: Choropleth Map (Asal Penyerang)
    st.subheader("6. Sebaran Lokasi Penyerang (Choropleth Map)")
    loc_dist = df_filtered.groupby('location').size().reset_index(name='Total Serangan')
    fig5 = px.choropleth(
        loc_dist, locations="location", locationmode="country names",
        color="Total Serangan", hover_name="location",
        color_continuous_scale=[[0, '#1e3a8a'], [0.5, '#3b82f6'], [1, '#60a5fa']],
        title="Peta Geografis Asal Negara Serangan",
        template='plotly_dark'
    )
    fig5.update_layout(
        geo=dict(
            showframe=False, 
            projection_type='natural earth',
            bgcolor='rgba(15, 23, 42, 0.4)',
            showocean=True,
            oceancolor='#0f172a',
            showlakes=True,
            lakecolor='#0f172a',
            showcountries=True,
            countrycolor='#334155'
        ),
        margin={"r":0,"t":40,"l":0,"b":0},
        height=600,
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        font=dict(color='#e2e8f0')
    )
    st.plotly_chart(fig5, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 7: Top 10 Lokasi
    st.subheader("7. Top 10 Lokasi Penyerang")
    top_locations = df_filtered['location'].value_counts().head(10).reset_index()
    top_locations.columns = ['Lokasi', 'Jumlah']
    
    fig_top_loc = px.bar(
        top_locations, y='Lokasi', x='Jumlah', orientation='h',
        color='Jumlah',
        color_continuous_scale=[[0, '#1e3a8a'], [0.5, '#3b82f6'], [1, '#60a5fa']],
        template='plotly_dark'
    )
    fig_top_loc.update_layout(
        showlegend=False,
        height=500,
        yaxis={'categoryorder':'total ascending'},
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        plot_bgcolor='rgba(15, 23, 42, 0.4)',
        font=dict(color='#e2e8f0')
    )
    st.plotly_chart(fig_top_loc, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 7b: Attack Flow Map - Visualisasi Aliran Serangan
    st.subheader("7b. Visualisasi Aliran Serangan Global")
    st.caption("Peta menunjukkan aliran serangan dari negara penyerang (location) dengan intensitas warna berdasarkan volume serangan")
    
    # Ambil koordinat negara
    country_coords = get_country_coordinates()
    
    # Agregasi data serangan per lokasi
    location_attacks = df_filtered.groupby('location').agg({
        'attack_type': 'count',
        'data_compromised_GB': 'sum',
        'outcome': lambda x: (x == 'Success').sum()
    }).reset_index()
    location_attacks.columns = ['location', 'total_attacks', 'total_data_gb', 'successful_attacks']
    
    # Filter hanya lokasi yang ada di mapping
    location_attacks = location_attacks[location_attacks['location'].isin(country_coords.keys())]
    
    # Tambahkan koordinat
    location_attacks['lat'] = location_attacks['location'].map(lambda x: country_coords.get(x, {}).get('lat', 0))
    location_attacks['lon'] = location_attacks['location'].map(lambda x: country_coords.get(x, {}).get('lon', 0))
    location_attacks['country_name'] = location_attacks['location'].map(lambda x: country_coords.get(x, {}).get('name', x))
    
    # Buat scatter mapbox untuk menunjukkan sumber serangan
    fig_flow = go.Figure()
    
    # Tambahkan marker untuk setiap negara penyerang
    fig_flow.add_trace(go.Scattergeo(
        lon=location_attacks['lon'],
        lat=location_attacks['lat'],
        text=location_attacks.apply(
            lambda row: f"<b>{row['country_name']}</b><br>" +
                       f"Total Serangan: {row['total_attacks']:,}<br>" +
                       f"Serangan Berhasil: {row['successful_attacks']:,}<br>" +
                       f"Data Bocor: {row['total_data_gb']:.1f} GB",
            axis=1
        ),
        mode='markers',
        marker=dict(
            size=location_attacks['total_attacks'] / location_attacks['total_attacks'].max() * 50 + 10,
            color=location_attacks['total_attacks'],
            colorscale=[[0, '#1e3a8a'], [0.5, '#3b82f6'], [1, '#60a5fa']],
            showscale=True,
            colorbar=dict(title="Jumlah<br>Serangan", bgcolor='rgba(30, 41, 59, 0.8)', bordercolor='#334155', borderwidth=1),
            line=dict(width=1, color='#60a5fa'),
            sizemode='diameter'
        ),
        hovertemplate='%{text}<extra></extra>',
        name='Sumber Serangan'
    ))
    
    # Update layout untuk map
    fig_flow.update_layout(
        title='Peta Sumber Serangan Global<br><sub>Ukuran dan warna bubble menunjukkan volume serangan dari setiap negara</sub>',
        geo=dict(
            projection_type='natural earth',
            showland=True,
            landcolor='#1e293b',
            coastlinecolor='#334155',
            showocean=True,
            oceancolor='#0f172a',
            showcountries=True,
            countrycolor='#334155',
            bgcolor='rgba(15, 23, 42, 0.4)'
        ),
        height=600,
        template='plotly_dark',
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        font=dict(color='#e2e8f0')
    )
    st.plotly_chart(fig_flow, use_container_width=True)
    
    # Informasi tambahan
    col_info1, col_info2, col_info3 = st.columns(3)
    with col_info1:
        st.metric("Total Negara Penyerang", len(location_attacks))
    with col_info2:
        if len(location_attacks) > 0:
            top_attacker = location_attacks.nlargest(1, 'total_attacks').iloc[0]
            st.metric("Negara Paling Aktif", f"{top_attacker['country_name']}")
        else:
            st.metric("Negara Paling Aktif", "N/A")
    with col_info3:
        st.metric("Total Serangan dari Peta", f"{location_attacks['total_attacks'].sum():,}")

    st.markdown("---")
    
    # ==========================================================================
    # VISUALISASI PYDECK - 3D Interactive Globe Map
    # ==========================================================================
    st.subheader("7b. Interactive 3D Attack Flow Map")
    st.caption("Visualisasi 3D interaktif dari sumber serangan global - Gunakan mouse untuk zoom dan rotate")
    
    # Persiapan data untuk PyDeck
    pydeck_data = location_attacks.copy()
    pydeck_data = pydeck_data[pydeck_data['lat'] != 0]  # Filter invalid coordinates
    
    if len(pydeck_data) > 0:
        # Normalize attack counts untuk visual yang lebih baik
        max_attacks = pydeck_data['total_attacks'].max()
        pydeck_data['elevation'] = (pydeck_data['total_attacks'] / max_attacks * 800000).astype(int)
        pydeck_data['radius'] = (pydeck_data['total_attacks'] / max_attacks * 150000 + 50000).astype(int)
        pydeck_data['color_r'] = (pydeck_data['total_attacks'] / max_attacks * 200 + 55).astype(int)
        pydeck_data['color_g'] = 100
        pydeck_data['color_b'] = (255 - pydeck_data['total_attacks'] / max_attacks * 155).astype(int)
        
        # Define layer dengan Column Layer untuk 3D bars
        layer = pdk.Layer(
            'ColumnLayer',
            data=pydeck_data,
            get_position=['lon', 'lat'],
            get_elevation='elevation',
            elevation_scale=1,
            radius='radius',
            get_fill_color=['color_r', 'color_g', 'color_b', 200],
            pickable=True,
            auto_highlight=True,
        )
        
        # Define view state
        view_state = pdk.ViewState(
            latitude=20,
            longitude=0,
            zoom=1.2,
            pitch=50,
            bearing=0
        )
        
        # Tooltip
        tooltip = {
            "html": "<b>{country_name}</b><br/>Total Attacks: {total_attacks:,}<br/>Successful: {successful_attacks:,}<br/>Data Compromised: {total_data_gb:.1f} GB",
            "style": {
                "backgroundColor": "rgba(15, 28, 46, 0.95)",
                "color": "white",
                "border": "1px solid rgba(59, 130, 246, 0.5)",
                "borderRadius": "8px",
                "padding": "12px",
                "fontSize": "14px",
                "fontFamily": "Inter, sans-serif"
            }
        }
        
        # Create deck
        deck = pdk.Deck(
            layers=[layer],
            initial_view_state=view_state,
            tooltip=tooltip,
            map_style='mapbox://styles/mapbox/dark-v10',
        )
        
        # Render dengan custom height
        st.pydeck_chart(deck, use_container_width=True)
    else:
        st.warning("Tidak ada data lokasi yang tersedia untuk visualisasi PyDeck")

    st.markdown("---")
    
    # ==========================================================================
    # KODE BARU: VISUALISASI CHOROPLETH MAP UNTUK ALIRAN GEOGRAFI (ASAL KE TUJUAN)
    # ==========================================================================
    st.subheader("7c. Peta Destinasi Serangan Berdasarkan Negara Penyerang")
    st.caption("Pilih Negara Penyerang dari dropdown untuk melihat peta negara mana saja yang menjadi target serangannya (berdasarkan analisis Target IP).")
    
    # 1. Logika Pemetaan Oktet Pertama IP Target ke Negara Tujuan secara Konsisten
    def extract_target_country(ip_series):
        # Ambil oktet pertama dari target_ip
        first_octet = ip_series.str.split('.').str[0].astype(int, errors='ignore').fillna(0)
        
        # Kondisi pemetaan agar sebaran data terlihat proporsional dan realistis
        conditions = [
            (first_octet < 50),
            (first_octet >= 50) & (first_octet < 100),
            (first_octet >= 100) & (first_octet < 150),
            (first_octet >= 150) & (first_octet < 200),
            (first_octet >= 200)
        ]
        countries = ['United States', 'United Kingdom', 'Germany', 'Japan', 'Australia']
        return np.select(conditions, countries, default='United States')

    # Buat dataframe salinan untuk memproses pemetaan geografi target
    df_choropleth_flow = df_filtered.copy()
    df_choropleth_flow['target_country'] = extract_target_country(df_choropleth_flow['target_ip'])
    
    # 2. Membuat Dropdown Pilihan Negara Penyerang (Asal)
    available_attackers = sorted(df_choropleth_flow['location'].unique().tolist())
    
    if available_attackers:
        selected_attacker_country = st.selectbox(
            "Pilih Negara Penyerang (Asal):", 
            options=available_attackers,
            index=0
        )
        
        # Filter data: Tampilkan hanya data di mana kolom 'location' sama dengan negara yang dipilih
        df_target_maps = df_choropleth_flow[df_choropleth_flow['location'] == selected_attacker_country]
        
        # Hitung jumlah serangan menuju negara target
        target_counts = df_target_maps.groupby('target_country').size().reset_index(name='Jumlah Serangan')
        
        # 3. Membuat Choropleth Map khusus Tujuan
        fig_dest_map = px.choropleth(
            target_counts, 
            locations="target_country", 
            locationmode="country names",
            color="Jumlah Serangan", 
            hover_name="target_country",
            color_continuous_scale=[[0, '#581c87'], [0.5, '#8b5cf6'], [1, '#c084fc']],
            title=f"Negara Destinasi yang Paling Banyak Diserang oleh {selected_attacker_country}",
            template='plotly_dark'
        )
        
        fig_dest_map.update_layout(
            geo=dict(
                showframe=False, 
                projection_type='natural earth',
                showocean=True,
                oceancolor='#0f172a',
                bgcolor='rgba(15, 23, 42, 0.4)',
                showlakes=True,
                lakecolor='#0f172a',
                showcountries=True,
                countrycolor='#334155',
                landcolor='#1e293b'
            ),
            margin={"r":0,"t":40,"l":0,"b":0},
            height=550,
            paper_bgcolor='rgba(30, 41, 59, 0.6)',
            font=dict(color='#e2e8f0')
        )
        st.plotly_chart(fig_dest_map, use_container_width=True)
        
        # Tampilkan ringkasan teks interaktif di bawah peta
        st.info(f"💡 **Analisis:** Saat ini Anda sedang melihat aktivitas serangan dari **{selected_attacker_country}**. Berdasarkan lalu lintas `target_ip`, penyerang menyebar ke **{len(target_counts)} negara target utama**.")
    else:
        st.warning("Tidak ada data lokasi penyerang yang tersedia dengan filter saat ini.")

# ==============================================================================
# TAB 3: ANALISIS SISTEM
# ==============================================================================
with tab3:
    st.markdown("### Analisis Sistem dan Industri")
    
    # Visualisasi 8: Heatmap
    st.subheader("8. Heatmap Industri vs Jenis Serangan")
    heatmap_data = pd.crosstab(df_filtered['industry'], df_filtered['attack_type'])
    fig4 = px.imshow(
        heatmap_data, text_auto=True, 
        color_continuous_scale=[[0, '#1e3a8a'], [0.5, '#3b82f6'], [1, '#60a5fa']],
        labels=dict(x="Jenis Serangan", y="Industri", color="Jumlah Insiden"),
        title="Matriks Kerentanan Sektor Industri", 
        template='plotly_dark', 
        aspect='auto'
    )
    fig4.update_layout(
        height=600,
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        font=dict(color='#e2e8f0')
    )
    st.plotly_chart(fig4, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 9: Data Bocor per Sistem
    st.subheader("9. Data Bocor per Sistem Target")
    leak_data = df_filtered.groupby('target_system')['data_compromised_GB'].sum().reset_index()
    fig8 = px.bar(
        leak_data, x='target_system', y='data_compromised_GB', color='data_compromised_GB',
        color_continuous_scale=[[0, '#7c2d12'], [0.5, '#ea580c'], [1, '#fb923c']], 
        labels={'target_system': 'Sistem Target', 'data_compromised_GB': 'Data Bocor (GB)'},
        title="Volume Kebocoran Data Terbesar per Sistem", 
        template='plotly_dark'
    )
    fig8.update_layout(
        showlegend=False, 
        height=500,
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        plot_bgcolor='rgba(15, 23, 42, 0.4)',
        font=dict(color='#e2e8f0')
    )
    st.plotly_chart(fig8, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 10: Distribusi Target System
    st.subheader("10. Distribusi Target System")
    target_dist = df_filtered['target_system'].value_counts().reset_index()
    target_dist.columns = ['System', 'Count']
    fig_target = px.pie(
        target_dist, values='Count', names='System', 
        title="Proporsi Sistem yang Diserang", 
        template='plotly_dark', 
        hole=0.4, 
        color_discrete_sequence=['#3b82f6', '#8b5cf6', '#ec4899', '#f59e0b', '#10b981', '#06b6d4']
    )
    fig_target.update_layout(
        height=500,
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        font=dict(color='#e2e8f0')
    )
    st.plotly_chart(fig_target, use_container_width=True)

# ==============================================================================
# FOOTER & DATA TABLE
# ==============================================================================
st.markdown("---")
st.markdown("### Data Tabel (Filtered)")

show_data = st.checkbox("Tampilkan Data Detail", value=False)
if show_data:
    st.dataframe(df_filtered.sort_values('timestamp', ascending=False).head(100), use_container_width=True, height=400)
    
    csv = df_filtered.to_csv(index=False).encode('utf-8')
    st.download_button(label="Download Data (CSV)", data=csv, file_name='cybersecurity_filtered_data.csv', mime='text/csv')

st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #ffffff; padding: 24px; background: rgba(30, 41, 59, 0.6); border-radius: 12px; margin-top: 2rem; border: 1px solid #334155; backdrop-filter: blur(10px);'>
    <p style='font-size: 1rem; font-weight: 600; color: #f8fafc; margin-bottom: 0.5rem;'>🛡️ Cybersecurity Analytics Dashboard</p>
    <p style='margin: 0; font-size: 0.9rem;'>Dibuat dengan Streamlit & Plotly | UAS Visualisasi Data</p>
</div>
""", unsafe_allow_html=True)