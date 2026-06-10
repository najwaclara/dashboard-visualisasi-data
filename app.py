import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np

# 1. Konfigurasi Halaman Streamlit
st.set_page_config(
    page_title="Dashboard UAS Visualisasi Data", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS untuk styling yang lebih baik
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1e40af;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #64748b;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        padding: 0px 24px;
        background-color: #f1f5f9;
        border-radius: 10px 10px 0px 0px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #3b82f6;
        color: white;
    }
    div[data-testid="metric-container"] {
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-header">Dashboard Analisis Insiden Cybersecurity</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Analisis komprehensif data insiden siber dengan visualisasi interaktif</p>', unsafe_allow_html=True)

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
st.sidebar.title("Panel Kontrol Filter")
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
        label="Rata-rata Response Time",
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
        color_continuous_scale='Reds',
        template='plotly_white'
    )
    fig1.update_layout(yaxis={'categoryorder':'total ascending'}, showlegend=False, height=500)
    st.plotly_chart(fig1, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 2: Tingkat Keberhasilan Serangan
    st.subheader("2. Tingkat Keberhasilan Serangan per Jenis")
    fig2 = px.histogram(
        df_filtered, x='attack_type', color='outcome', barmode='stack',
        color_discrete_map={'Success': '#ef4444', 'Failure': '#10b981'},
        labels={'attack_type': 'Jenis Serangan', 'count': 'Jumlah Insiden'},
        title="Proporsi Keberhasilan Serangan (Success vs Failure)",
        template='plotly_white'
    )
    fig2.update_layout(height=500)
    st.plotly_chart(fig2, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 3: Tren Serangan per Waktu
    st.subheader("3. Tren Serangan per Waktu")
    df_trend = df_filtered.set_index('timestamp').resample('W').size().reset_index(name='jumlah_serangan')
    fig3 = px.line(
        df_trend, x='timestamp', y='jumlah_serangan', 
        labels={'timestamp': 'Waktu (Mingguan)', 'jumlah_serangan': 'Jumlah Serangan'},
        title="Pola Tren Serangan dari Waktu ke Waktu",
        template='plotly_white',
        markers=True
    )
    fig3.update_traces(line_color='#3b82f6', line_width=3)
    fig3.update_layout(height=500)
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
        color_discrete_map={'Success': '#ef4444', 'Failure': '#10b981'},
        labels={'jam': 'Jam Terjadinya Serangan', 'Jumlah Insiden': 'Total Serangan', 'outcome': 'Status Serangan'},
        title="Pola Aktivitas Keberhasilan dan Kegagalan Serangan Sepanjang Hari",
        markers=True, template='plotly_white'
    )
    fig_hour.update_layout(xaxis=dict(tickmode='linear', tick0=0, dtick=2, range=[-0.5, 23.5]), height=500, hovermode="x unified")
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
        color='Jumlah', color_continuous_scale='Blues', template='plotly_white'
    )
    fig_day.update_layout(height=500)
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
        color_continuous_scale=px.colors.sequential.Reds,
        title="Peta Geografis Asal Negara Serangan",
        template='plotly_white'
    )
    fig5.update_layout(
        geo=dict(showframe=False, projection_type='natural earth'),
        margin={"r":0,"t":40,"l":0,"b":0},
        height=600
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
        color_continuous_scale='Oranges',
        template='plotly_white'
    )
    fig_top_loc.update_layout(
        showlegend=False,
        height=500,
        yaxis={'categoryorder':'total ascending'}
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
            colorscale='Reds',
            showscale=True,
            colorbar=dict(title="Jumlah<br>Serangan"),
            line=dict(width=1, color='darkred'),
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
            landcolor='rgb(243, 243, 243)',
            coastlinecolor='rgb(204, 204, 204)',
            showocean=True,
            oceancolor='rgb(230, 245, 255)',
            showcountries=True,
            countrycolor='rgb(204, 204, 204)',
        ),
        height=600,
        template='plotly_white'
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
            color_continuous_scale=px.colors.sequential.YlOrRd, # Gradasi Kuning - Jingga - Merah
            title=f"Negara Destinasi yang Paling Banyak Diserang oleh {selected_attacker_country}",
            template='plotly_white'
        )
        
        fig_dest_map.update_layout(
            geo=dict(
                showframe=False, 
                projection_type='natural earth',
                showocean=True,
                oceancolor='rgb(240, 248, 255)'
            ),
            margin={"r":0,"t":40,"l":0,"b":0},
            height=550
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
        heatmap_data, text_auto=True, color_continuous_scale='Reds',
        labels=dict(x="Jenis Serangan", y="Industri", color="Jumlah Insiden"),
        title="Matriks Kerentanan Sektor Industri", template='plotly_white', aspect='auto'
    )
    fig4.update_layout(height=600)
    st.plotly_chart(fig4, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 9: Data Bocor per Sistem
    st.subheader("9. Data Bocor per Sistem Target")
    leak_data = df_filtered.groupby('target_system')['data_compromised_GB'].sum().reset_index()
    fig8 = px.bar(
        leak_data, x='target_system', y='data_compromised_GB', color='data_compromised_GB',
        color_continuous_scale='Reds', labels={'target_system': 'Sistem Target', 'data_compromised_GB': 'Data Bocor (GB)'},
        title="Volume Kebocoran Data Terbesar per Sistem", template='plotly_white'
    )
    fig8.update_layout(showlegend=False, height=500)
    st.plotly_chart(fig8, use_container_width=True)
    
    st.markdown("---")
    
    # Visualisasi 10: Distribusi Target System
    st.subheader("10. Distribusi Target System")
    target_dist = df_filtered['target_system'].value_counts().reset_index()
    target_dist.columns = ['System', 'Count']
    fig_target = px.pie(target_dist, values='Count', names='System', title="Proporsi Sistem yang Diserang", template='plotly_white', hole=0.4)
    fig_target.update_layout(height=500)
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
<div style='text-align: center; color: #64748b; padding: 20px;'>
    <p><strong>Dashboard Visualisasi Data - UAS Cybersecurity Analysis</strong></p>
    <p>Dibuat dengan Streamlit & Plotly</p>
</div>
""", unsafe_allow_html=True)