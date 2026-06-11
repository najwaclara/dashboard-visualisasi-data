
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
    initial_sidebar_state="expanded"  # Sidebar permanently open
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
       HIDE SIDEBAR TOGGLE BUTTON COMPLETELY
       ======================================== */
    /* Hide all possible toggle button variations */
    button[data-testid="collapsedControl"],
    button[data-testid="baseButton-header"],
    button[kind="header"],
    [data-testid="stSidebarNav"] button,
    section[data-testid="stSidebar"] button[kind="header"] {
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
        pointer-events: none !important;
        width: 0 !important;
        height: 0 !important;
        padding: 0 !important;
        margin: 0 !important;
    }
    
    /* Hide keyboard_double_arrow_left text */
    section[data-testid="stSidebar"] button span,
    section[data-testid="stSidebar"] [data-testid="stSidebarCollapse"],
    [data-testid="stSidebarCollapse"] {
        display: none !important;
        visibility: hidden !important;
    }
    
    /* Prevent sidebar from collapsing */
    section[data-testid="stSidebar"] {
        min-width: 21rem !important;
        max-width: 21rem !important;
        transform: none !important;
        transition: none !important;
    }
    
    section[data-testid="stSidebar"][aria-expanded="false"] {
        transform: translateX(0) !important;
        margin-left: 0 !important;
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
    # Step 1: Select Year
    available_years = sorted(df['timestamp'].dt.year.unique())
    selected_year = st.sidebar.selectbox("Pilih Tahun", available_years, key="jam_year")
    
    # Step 2: Select Month
    df_year = df[df['timestamp'].dt.year == selected_year]
    available_months = sorted(df_year['timestamp'].dt.month.unique())
    month_names = {1: 'Januari', 2: 'Februari', 3: 'Maret', 4: 'April', 
                   5: 'Mei', 6: 'Juni', 7: 'Juli', 8: 'Agustus',
                   9: 'September', 10: 'Oktober', 11: 'November', 12: 'Desember'}
    
    selected_month = st.sidebar.selectbox(
        "Pilih Bulan",
        options=available_months,
        format_func=lambda x: month_names[x],
        key="jam_month"
    )
    
    # Step 3: Select Day(s)
    df_month = df[
        (df['timestamp'].dt.year == selected_year) & 
        (df['timestamp'].dt.month == selected_month)
    ]
    available_days = sorted(df_month['timestamp'].dt.day.unique())
    
    selected_days = st.sidebar.multiselect(
        "Pilih Tanggal",
        options=available_days,
        default=available_days[:5] if len(available_days) > 5 else available_days,
        key="jam_days"
    )
    
    if selected_days:
        # Step 4: Select Hour(s)
        df_days = df[
            (df['timestamp'].dt.year == selected_year) & 
            (df['timestamp'].dt.month == selected_month) &
            (df['timestamp'].dt.day.isin(selected_days))
        ]
        
        available_hours = sorted(df_days['jam'].unique())
        selected_hours = st.sidebar.multiselect(
            "Pilih Jam (0-23)",
            options=available_hours,
            default=available_hours[:6] if len(available_hours) > 6 else available_hours,
            format_func=lambda x: f"{x:02d}:00",
            key="jam_hours"
        )
        
        if selected_hours:
            df_time_filtered = df[
                (df['timestamp'].dt.year == selected_year) & 
                (df['timestamp'].dt.month == selected_month) &
                (df['timestamp'].dt.day.isin(selected_days)) &
                (df['jam'].isin(selected_hours))
            ]
        else:
            df_time_filtered = df_days
    else:
        df_time_filtered = df_month

# Filter Industri
st.sidebar.subheader("Industri")

industry_filter_type = st.sidebar.selectbox(
    "Pilih Filter Industri",
    ["Semua Industri", "Pilih Spesifik"],
    key="ind_filter"
)

if industry_filter_type == "Semua Industri":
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

attack_filter_type = st.sidebar.selectbox(
    "Pilih Filter Serangan",
    ["Semua Jenis Serangan", "Pilih Spesifik"],
    key="att_filter"
)

if attack_filter_type == "Semua Jenis Serangan":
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
    "Pilih Status",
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
    "Pilih Rentang Severity",
    min_value=min_sev,
    max_value=max_sev,
    value=(min_sev, max_sev)
)

# Filter Lokasi
st.sidebar.subheader("Lokasi Penyerang")

location_filter_type = st.sidebar.selectbox(
    "Pilih Filter Lokasi",
    ["Semua Lokasi", "Pilih Spesifik"],
    key="loc_filter"
)

if location_filter_type == "Semua Lokasi":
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

system_filter_type = st.sidebar.selectbox(
    "Pilih Filter Sistem",
    ["Semua Sistem", "Pilih Spesifik"],
    key="sys_filter"
)

if system_filter_type == "Semua Sistem":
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
# METRICS SUMMARY - KPI Cards dengan Custom Styling
# ==============================================================================

# Calculate metrics
total_attacks = len(df_filtered)
successful_attacks = len(df_filtered[df_filtered['outcome']=='Success'])
success_rate = (successful_attacks / total_attacks * 100) if total_attacks > 0 else 0
total_data_compromised = df_filtered['data_compromised_GB'].sum()
avg_data = df_filtered['data_compromised_GB'].mean()
avg_response_time = df_filtered['response_time_min'].mean()
max_response_time = df_filtered['response_time_min'].max()
avg_severity = df_filtered['attack_severity'].mean()
max_severity = df_filtered['attack_severity'].max()

# Custom CSS for metric cards
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, rgba(30, 58, 138, 0.4) 0%, rgba(59, 130, 246, 0.25) 100%);
        border: 1px solid rgba(59, 130, 246, 0.5);
        border-radius: 16px;
        padding: 24px 20px;
        box-shadow: 0 4px 24px rgba(0, 0, 0, 0.5), 0 0 40px rgba(59, 130, 246, 0.15);
        transition: all 0.3s ease;
        backdrop-filter: blur(12px);
        height: 100%;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, #3b82f6, #8b5cf6, #3b82f6);
        background-size: 200% 100%;
        animation: shimmer 3s linear infinite;
    }
    
    @keyframes shimmer {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }
    
    .metric-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 32px rgba(59, 130, 246, 0.4), 0 0 60px rgba(59, 130, 246, 0.2);
        border-color: rgba(59, 130, 246, 0.7);
    }
    
    .metric-label {
        font-size: 0.75rem;
        font-weight: 700;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 900;
        color: #ffffff;
        text-shadow: 0 2px 12px rgba(59, 130, 246, 0.6);
        margin-bottom: 8px;
        line-height: 1;
    }
    
    .metric-delta {
        font-size: 0.85rem;
        font-weight: 600;
        padding: 4px 12px;
        border-radius: 20px;
        display: inline-block;
        margin-top: 8px;
    }
    
    .metric-delta.success {
        background: rgba(16, 185, 129, 0.2);
        color: #6ee7b7;
        border: 1px solid rgba(16, 185, 129, 0.3);
    }
    
    .metric-delta.danger {
        background: rgba(239, 68, 68, 0.2);
        color: #fca5a5;
        border: 1px solid rgba(239, 68, 68, 0.3);
    }
    
    .metric-delta.info {
        background: rgba(59, 130, 246, 0.2);
        color: #93c5fd;
        border: 1px solid rgba(59, 130, 246, 0.3);
    }
    
    .metric-icon {
        font-size: 1.2rem;
        opacity: 0.8;
    }
    
    .section-title {
        font-size: 1.5rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 2rem;
        padding-bottom: 0.75rem;
        border-bottom: 2px solid rgba(59, 130, 246, 0.3);
        text-shadow: 0 2px 8px rgba(59, 130, 246, 0.4);
    }
</style>
""", unsafe_allow_html=True)

# Section Title
st.markdown('<div class="section-title">📊 Ringkasan Statistik</div>', unsafe_allow_html=True)

# Create 5 columns for metrics
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">
            <span class="metric-icon">🎯</span>
            Total Serangan
        </div>
        <div class="metric-value">{total_attacks:,}</div>
        <div class="metric-delta success">
            ↑ {successful_attacks:,} Berhasil
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">
            <span class="metric-icon">📈</span>
            Tingkat Keberhasilan
        </div>
        <div class="metric-value">{success_rate:.1f}%</div>
        <div class="metric-delta danger">
            ↑ {successful_attacks:,} insiden
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">
            <span class="metric-icon">💾</span>
            Total Data Bocor
        </div>
        <div class="metric-value">{total_data_compromised:,.0f}</div>
        <div class="metric-delta info">
            ↑ Avg: {avg_data:.1f} GB
        </div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">
            <span class="metric-icon">⏱️</span>
            Response Time
        </div>
        <div class="metric-value">{avg_response_time:.0f} min</div>
        <div class="metric-delta info">
            ↑ Max: {max_response_time:.0f} min
        </div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">
            <span class="metric-icon">⚠️</span>
            Rata-rata Severity
        </div>
        <div class="metric-value">{avg_severity:.1f}/10</div>
        <div class="metric-delta danger">
            ↑ Max: {max_severity}
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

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
    st.subheader("Distribusi Jenis Serangan")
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
    st.subheader("Tingkat Keberhasilan Serangan per Jenis")
    
    # Prepare data for grouped bar chart
    success_failure_by_attack = df_filtered.groupby(['attack_type', 'outcome']).size().reset_index(name='count')
    
    fig2 = px.bar(
        success_failure_by_attack, 
        x='attack_type', 
        y='count', 
        color='outcome',
        barmode='group',  # Changed to grouped
        color_discrete_map={'Success': '#ef4444', 'Failure': '#3b82f6'},
        labels={'attack_type': 'Jenis Serangan', 'count': 'Jumlah Insiden', 'outcome': 'Status'},
        title="Perbandingan Keberhasilan dan Kegagalan Serangan per Jenis",
        template='plotly_dark'
    )
    fig2.update_layout(
        height=500,
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        plot_bgcolor='rgba(15, 23, 42, 0.4)',
        font=dict(color='#e2e8f0'),
        xaxis_tickangle=-45,
        legend=dict(
            title=dict(text='Status Serangan'),
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    st.plotly_chart(fig2, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 3: Tren Serangan per Waktu
    st.subheader("Tren Serangan per Waktu")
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
    st.subheader("Analisis Tren Jam Serangan Berdasarkan Status (Success vs Failure)")
    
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
    
    # Visualisasi 5: Heatmap Hari × Jam Serangan
    st.subheader("Heatmap Pola Serangan: Hari × Jam")
    
    # Prepare data for heatmap
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    day_indo = {'Monday': 'Senin', 'Tuesday': 'Selasa', 'Wednesday': 'Rabu', 
                'Thursday': 'Kamis', 'Friday': 'Jumat', 'Saturday': 'Sabtu', 'Sunday': 'Minggu'}
    
    # Create pivot table: rows=days, columns=hours, values=count of attacks
    heatmap_data = df_filtered.groupby(['hari', 'jam']).size().reset_index(name='count')
    heatmap_pivot = heatmap_data.pivot(index='hari', columns='jam', values='count').fillna(0)
    
    # Reorder days
    heatmap_pivot = heatmap_pivot.reindex(day_order)
    
    # Rename days to Indonesian
    heatmap_pivot.index = [day_indo.get(day, day) for day in heatmap_pivot.index]
    
    fig_heatmap = px.imshow(
        heatmap_pivot,
        labels=dict(x="Jam dalam Sehari", y="Hari dalam Seminggu", color="Jumlah Serangan"),
        title="Intensitas Serangan Berdasarkan Hari dan Jam",
        color_continuous_scale=[[0, '#0f172a'], [0.3, '#1e3a8a'], [0.6, '#3b82f6'], [0.8, '#60a5fa'], [1, '#93c5fd']],
        aspect="auto",
        template='plotly_dark'
    )
    
    fig_heatmap.update_layout(
        height=500,
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        plot_bgcolor='rgba(15, 23, 42, 0.4)',
        font=dict(color='#e2e8f0'),
        xaxis=dict(
            tickmode='linear',
            tick0=0,
            dtick=2,
            title='Jam (0-23)'
        ),
        yaxis=dict(
            title='Hari'
        )
    )
    
    fig_heatmap.update_traces(
        hovertemplate='<b>%{y}</b><br>Jam: %{x}:00<br>Jumlah Serangan: %{z}<extra></extra>'
    )
    
    st.plotly_chart(fig_heatmap, use_container_width=True)

# ==============================================================================
# TAB 2: ANALISIS GEOGRAFIS
# ==============================================================================
with tab2:
    st.markdown("### Analisis Geografis dan Lokasi Serangan")
    
    # Visualisasi 6: Top 10 Lokasi Penyerang (dari chart 7 lama)
    st.subheader("Top 10 Lokasi Penyerang")
    top_locations = df_filtered['location'].value_counts().head(10).reset_index()
    top_locations.columns = ['Lokasi', 'Jumlah']
    
    fig_top_loc = px.bar(
        top_locations, y='Lokasi', x='Jumlah', orientation='h',
        color='Jumlah',
        color_continuous_scale=[[0, '#1e3a8a'], [0.5, '#3b82f6'], [1, '#60a5fa']],
        labels={'Lokasi': 'Negara Penyerang', 'Jumlah': 'Jumlah Serangan'},
        title="Negara dengan Jumlah Serangan Terbanyak",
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
    
    # Visualisasi 7: Arc Map - Penyerang ke Target
    st.subheader("Arc Map: Aliran Serangan Penyerang → Target")
    st.caption("Visualisasi garis lengkung menunjukkan aliran serangan dari negara penyerang ke negara target")
    
    # Ambil koordinat negara
    country_coords = get_country_coordinates()
    
    # Fungsi untuk extract target country dari IP
    def extract_target_country(ip_series):
        first_octet = ip_series.str.split('.').str[0].astype(int, errors='ignore').fillna(0)
        conditions = [
            (first_octet < 50),
            (first_octet >= 50) & (first_octet < 100),
            (first_octet >= 100) & (first_octet < 150),
            (first_octet >= 150) & (first_octet < 200),
            (first_octet >= 200)
        ]
        countries = ['USA', 'UK', 'Germany', 'Japan', 'Australia']
        return np.select(conditions, countries, default='USA')
    
    # Prepare arc data
    df_arc = df_filtered.copy()
    df_arc['target_country'] = extract_target_country(df_arc['target_ip'])
    
    # Aggregate flows
    arc_flows = df_arc.groupby(['location', 'target_country']).size().reset_index(name='flow_count')
    arc_flows = arc_flows[arc_flows['location'] != arc_flows['target_country']]  # Remove self-attacks
    
    # Add coordinates
    arc_flows['source_lat'] = arc_flows['location'].map(lambda x: country_coords.get(x, {}).get('lat', 0))
    arc_flows['source_lon'] = arc_flows['location'].map(lambda x: country_coords.get(x, {}).get('lon', 0))
    arc_flows['target_lat'] = arc_flows['target_country'].map(lambda x: country_coords.get(x, {}).get('lat', 0))
    arc_flows['target_lon'] = arc_flows['target_country'].map(lambda x: country_coords.get(x, {}).get('lon', 0))
    arc_flows['source_name'] = arc_flows['location'].map(lambda x: country_coords.get(x, {}).get('name', x))
    arc_flows['target_name'] = arc_flows['target_country'].map(lambda x: country_coords.get(x, {}).get('name', x))
    
    # Filter valid coordinates
    arc_flows = arc_flows[
        (arc_flows['source_lat'] != 0) & 
        (arc_flows['target_lat'] != 0)
    ]
    
    # Get top flows for better visualization
    arc_flows = arc_flows.nlargest(25, 'flow_count')
    
    if len(arc_flows) > 0:
        # Create figure with Plotly Scattergeo
        fig_arc = go.Figure()
        
        # Add arc lines (curved paths)
        for idx, row in arc_flows.iterrows():
            # Normalize flow count for line width
            line_width = (row['flow_count'] / arc_flows['flow_count'].max() * 3) + 0.5
            
            # Determine color based on flow intensity
            if row['flow_count'] > arc_flows['flow_count'].quantile(0.75):
                line_color = 'rgba(239, 68, 68, 0.8)'  # Red for high volume
            elif row['flow_count'] > arc_flows['flow_count'].quantile(0.5):
                line_color = 'rgba(251, 146, 60, 0.7)'  # Orange for medium
            else:
                line_color = 'rgba(96, 165, 250, 0.6)'  # Blue for low
            
            fig_arc.add_trace(go.Scattergeo(
                lon=[row['source_lon'], row['target_lon']],
                lat=[row['source_lat'], row['target_lat']],
                mode='lines',
                line=dict(width=line_width, color=line_color),
                opacity=0.7,
                hovertemplate=f"<b>{row['source_name']} → {row['target_name']}</b><br>" +
                             f"Serangan: {row['flow_count']:,}<extra></extra>",
                showlegend=False
            ))
        
        # Add source markers (attackers)
        source_agg = arc_flows.groupby(['location', 'source_lat', 'source_lon', 'source_name']).agg({
            'flow_count': 'sum'
        }).reset_index()
        
        fig_arc.add_trace(go.Scattergeo(
            lon=source_agg['source_lon'],
            lat=source_agg['source_lat'],
            mode='markers',
            marker=dict(
                size=source_agg['flow_count'] / source_agg['flow_count'].max() * 15 + 8,
                color='#ef4444',
                line=dict(width=2, color='#fee2e2'),
                sizemode='diameter',
                opacity=0.9
            ),
            text=source_agg.apply(
                lambda x: f"<b>Penyerang: {x['source_name']}</b><br>Total Serangan: {x['flow_count']:,}",
                axis=1
            ),
            hovertemplate='%{text}<extra></extra>',
            name='Sumber Serangan',
            showlegend=True
        ))
        
        # Add target markers
        target_agg = arc_flows.groupby(['target_country', 'target_lat', 'target_lon', 'target_name']).agg({
            'flow_count': 'sum'
        }).reset_index()
        
        fig_arc.add_trace(go.Scattergeo(
            lon=target_agg['target_lon'],
            lat=target_agg['target_lat'],
            mode='markers',
            marker=dict(
                size=target_agg['flow_count'] / target_agg['flow_count'].max() * 15 + 8,
                color='#3b82f6',
                line=dict(width=2, color='#dbeafe'),
                sizemode='diameter',
                opacity=0.9
            ),
            text=target_agg.apply(
                lambda x: f"<b>Target: {x['target_name']}</b><br>Total Serangan Diterima: {x['flow_count']:,}",
                axis=1
            ),
            hovertemplate='%{text}<extra></extra>',
            name='Target Serangan',
            showlegend=True
        ))
        
        # Update layout
        fig_arc.update_layout(
            title='Peta Aliran Serangan Global: Penyerang (Merah) → Target (Biru)',
            geo=dict(
                projection_type='orthographic',  # Globe view
                showland=True,
                landcolor='#1e293b',
                coastlinecolor='#475569',
                coastlinewidth=1,
                showocean=True,
                oceancolor='#0f172a',
                showcountries=True,
                countrycolor='#334155',
                countrywidth=0.5,
                bgcolor='rgba(15, 23, 42, 0.4)',
                center=dict(lat=20, lon=10),  # Center view
                projection=dict(
                    rotation=dict(lon=0, lat=0, roll=0),
                    scale=1
                )
            ),
            height=700,
            paper_bgcolor='rgba(30, 41, 59, 0.6)',
            font=dict(color='#e2e8f0', size=12),
            showlegend=True,
            legend=dict(
                x=0.02,
                y=0.98,
                bgcolor='rgba(15, 28, 46, 0.8)',
                bordercolor='#3b82f6',
                borderwidth=1
            ),
            template='plotly_dark'
        )
        
        st.plotly_chart(fig_arc, use_container_width=True)
        
        # Add legend explanation
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("🔴 **Merah**: Negara Penyerang")
        with col2:
            st.markdown("🔵 **Biru**: Negara Target")
        with col3:
            st.markdown("📊 **Ketebalan Garis**: Volume Serangan")
        
        # Info box
        st.info(f"🌐 Menampilkan **{len(arc_flows)}** aliran serangan teratas dari {len(source_agg)} negara penyerang ke {len(target_agg)} negara target.")
    else:
        st.warning("Tidak ada data aliran serangan yang tersedia untuk visualisasi Arc Map")
    
    st.markdown("---")
    
    # Visualisasi 8: Bubble Chart Negara yang Diserang
    st.subheader("Bubble Chart Negara yang Diserang")
    st.caption("Ukuran bubble menunjukkan volume data bocor (GB), warna menunjukkan jumlah serangan diterima")
    
    # Extract target countries and aggregate
    df_target = df_filtered.copy()
    df_target['target_country'] = extract_target_country(df_target['target_ip'])
    
    # Aggregate data per target country
    target_attacks = df_target.groupby('target_country').agg({
        'attack_type': 'count',
        'data_compromised_GB': 'sum',
        'outcome': lambda x: (x == 'Success').sum()
    }).reset_index()
    target_attacks.columns = ['target_country', 'total_attacks_received', 'total_data_compromised_GB', 'successful_attacks_received']
    
    # Filter only countries in mapping
    target_attacks = target_attacks[target_attacks['target_country'].isin(country_coords.keys())]
    
    # Add coordinates
    target_attacks['lat'] = target_attacks['target_country'].map(lambda x: country_coords.get(x, {}).get('lat', 0))
    target_attacks['lon'] = target_attacks['target_country'].map(lambda x: country_coords.get(x, {}).get('lon', 0))
    target_attacks['country_name'] = target_attacks['target_country'].map(lambda x: country_coords.get(x, {}).get('name', x))
    
    # Create bubble chart with size = data_compromised_GB
    fig_target_bubble = px.scatter_geo(
        target_attacks,
        lat='lat',
        lon='lon',
        size='total_data_compromised_GB',  # Bubble size based on data leaked
        color='total_attacks_received',      # Color based on number of attacks
        hover_name='country_name',
        hover_data={
            'lat': False,
            'lon': False,
            'total_attacks_received': ':,',
            'successful_attacks_received': ':,',
            'total_data_compromised_GB': ':.1f'
        },
        size_max=50,
        color_continuous_scale=[[0, '#6366f1'], [0.3, '#8b5cf6'], [0.6, '#d946ef'], [1, '#ec4899']],  # Purple gradient
        labels={
            'total_attacks_received': 'Serangan Diterima',
            'successful_attacks_received': 'Serangan Berhasil Diterima',
            'total_data_compromised_GB': 'Data Bocor (GB)'
        },
        title='Negara Target Serangan: Volume Data Bocor<br><sub>Ukuran bubble = Data bocor (GB), Warna = Jumlah serangan</sub>',
        template='plotly_dark'
    )
    
    fig_target_bubble.update_layout(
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
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        font=dict(color='#e2e8f0'),
        coloraxis_colorbar=dict(
            title="Serangan<br>Diterima",
            bgcolor='rgba(30, 41, 59, 0.8)',
            bordercolor='#334155',
            borderwidth=1,
            tickformat=','
        )
    )
    
    st.plotly_chart(fig_target_bubble, use_container_width=True)
    
    # Info metrics for target countries
    col_t1, col_t2, col_t3, col_t4 = st.columns(4)
    with col_t1:
        st.metric("Total Negara Target", len(target_attacks))
    with col_t2:
        if len(target_attacks) > 0:
            most_attacked = target_attacks.nlargest(1, 'total_attacks_received').iloc[0]
            st.metric("Paling Sering Diserang", f"{most_attacked['country_name']}")
    with col_t3:
        if len(target_attacks) > 0:
            most_leaked = target_attacks.nlargest(1, 'total_data_compromised_GB').iloc[0]
            st.metric("Data Paling Bocor", f"{most_leaked['country_name']}", 
                     f"{most_leaked['total_data_compromised_GB']:.1f} GB")
    with col_t4:
        total_leaked = target_attacks['total_data_compromised_GB'].sum()
        st.metric("Total Data Bocor", f"{total_leaked:.1f} GB")

# ==============================================================================
# TAB 3: ANALISIS SISTEM
# ==============================================================================
with tab3:
    st.markdown("### Analisis Sistem dan Industri")
    
    # Visualisasi 8: Heatmap
    st.subheader("Heatmap Industri vs Jenis Serangan")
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
    
    # Visualisasi 9: Data Bocor per Sistem (Treemap)
    st.subheader("Treemap Data Bocor per Sistem Target")
    leak_data = df_filtered.groupby('target_system')['data_compromised_GB'].sum().reset_index()
    leak_data.columns = ['Sistem', 'Data Bocor (GB)']
    
    # Add percentage
    leak_data['Persentase'] = (leak_data['Data Bocor (GB)'] / leak_data['Data Bocor (GB)'].sum() * 100).round(1)
    
    # Create treemap
    fig8 = px.treemap(
        leak_data, 
        path=['Sistem'], 
        values='Data Bocor (GB)',
        color='Data Bocor (GB)',
        color_continuous_scale=[[0, '#1e3a8a'], [0.5, '#3b82f6'], [1, '#60a5fa']],
        title="Volume Kebocoran Data per Sistem Target",
        template='plotly_dark',
        hover_data={'Data Bocor (GB)': ':.1f', 'Persentase': ':.1f'}
    )
    
    # Customize text inside treemap boxes
    fig8.update_traces(
        texttemplate='<b>%{label}</b><br>%{value:.1f} GB<br>(%{percentRoot:.1f}%)',
        textposition='middle center',
        textfont=dict(size=14, color='white', family='Inter'),
        marker=dict(
            line=dict(width=2, color='#0f172a')
        ),
        hovertemplate='<b>%{label}</b><br>Data Bocor: %{value:.1f} GB<br>Persentase: %{percentRoot:.1f}%<extra></extra>'
    )
    
    fig8.update_layout(
        height=600,
        paper_bgcolor='rgba(30, 41, 59, 0.6)',
        font=dict(color='#e2e8f0'),
        coloraxis_colorbar=dict(
            title="Data Bocor<br>(GB)",
            bgcolor='rgba(30, 41, 59, 0.8)',
            bordercolor='#334155',
            borderwidth=1,
            tickformat='.1f'
        ),
        margin=dict(t=50, l=10, r=10, b=10)
    )
    
    st.plotly_chart(fig8, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 10: Distribusi Target System
    st.subheader("Distribusi Target System")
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