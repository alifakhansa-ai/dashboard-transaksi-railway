import os
from datetime import date, datetime
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine, text

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="Portal Mitra & Dashboard Transaksi",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Custom CSS: Dark Emerald Glassmorphism
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    .stApp {
        background: radial-gradient(circle at 15% 15%, #0d2b1e 0%, #06100c 45%, #040a07 100%);
        color: #f0fdf4;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    header[data-testid="stHeader"] {background: transparent;}
    #MainMenu, footer {visibility: hidden;}
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 6.5rem;
        max-width: 1200px;
    }

    /* Status Pill Live */
    .status-pill {
        background: rgba(16, 185, 129, 0.12);
        border: 1px solid rgba(16, 185, 129, 0.35);
        color: #34d399;
        padding: 8px 18px;
        border-radius: 999px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-flex;
        align-items: center;
        gap: 8px;
    }
    .dot-live {
        height: 8px;
        width: 8px;
        background-color: #10b981;
        border-radius: 50%;
        display: inline-block;
        box-shadow: 0 0 8px #10b981;
    }

    /* Hero Card */
    .hero-card {
        background: linear-gradient(145deg, rgba(16, 36, 27, 0.85), rgba(8, 20, 15, 0.92));
        border: 1px solid rgba(52, 211, 153, 0.22);
        border-radius: 26px;
        padding: 2rem 2.2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.45);
    }
    .hero-title {
        font-size: 2.15rem;
        font-weight: 800;
        line-height: 1.2;
        color: #ffffff;
        margin-bottom: 0.4rem;
    }
    .hero-highlight { color: #10b981; }
    .hero-sub {
        color: #9ca3af;
        font-size: 0.96rem;
        margin-bottom: 1.6rem;
    }

    /* KPI Grid */
    .kpi-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        gap: 16px;
    }
    .kpi-box {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(255, 255, 255, 0.09);
        border-radius: 18px;
        padding: 1.2rem 1.4rem;
        transition: all 0.25s ease;
    }
    .kpi-box:hover {
        transform: translateY(-3px);
        border-color: rgba(16, 185, 129, 0.6);
        background: rgba(16, 185, 129, 0.06);
    }
    .kpi-value {
        font-size: 1.7rem;
        font-weight: 800;
        color: #ffffff;
        margin-bottom: 4px;
    }
    .kpi-value.green { color: #10b981; }
    .kpi-label {
        font-size: 0.85rem;
        color: #9ca3af;
        font-weight: 500;
    }

    /* Section Card */
    .section-card {
        background: linear-gradient(145deg, rgba(14, 30, 23, 0.8), rgba(7, 17, 13, 0.9));
        border: 1px solid rgba(52, 211, 153, 0.18);
        border-radius: 24px;
        padding: 1.5rem 1.8rem;
        margin-bottom: 1.5rem;
    }
    .section-tag {
        color: #10b981;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 4px;
    }
    .section-heading {
        color: #ffffff;
        font-size: 1.3rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }

    /* Input, NumberInput, Selectbox Pill */
    div[data-baseweb="input"] > div, div[data-baseweb="select"] > div {
        background-color: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(52, 211, 153, 0.25) !important;
        border-radius: 14px !important;
        color: #ffffff !important;
    }
    input { color: #ffffff !important; }
    label { color: #d1d5db !important; font-weight: 600 !important; }

    /* Form Container */
    [data-testid="stForm"] {
        background: rgba(16, 36, 27, 0.55);
        border: 1px solid rgba(52, 211, 153, 0.25);
        border-radius: 20px;
        padding: 1.5rem;
    }

    /* Tombol Pill Hijau */
    .stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(135deg, #10b981, #059669) !important;
        color: #ffffff !important;
        border: none !important;
        border-radius: 999px !important;
        padding: 0.55rem 1.6rem !important;
        font-weight: 700 !important;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.35) !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(16, 185, 129, 0.55) !important;
    }

    /* Tab Navigasi Pill */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background: rgba(10, 25, 18, 0.85);
        padding: 8px 12px;
        border-radius: 999px;
        border: 1px solid rgba(52, 211, 153, 0.25);
        width: fit-content;
        margin-bottom: 1.2rem;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 999px;
        padding: 8px 20px;
        color: #9ca3af;
        font-weight: 600;
        border: none !important;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #10b981, #059669) !important;
        color: #ffffff !important;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.4);
    }
    .stTabs [data-baseweb="tab-highlight"] { display: none; }

    /* Floating Bottom Navbar */
    .bottom-nav {
        position: fixed;
        bottom: 16px;
        left: 50%;
        transform: translateX(-50%);
        width: 92%;
        max-width: 720px;
        background: rgba(12, 28, 21, 0.88);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(52, 211, 153, 0.3);
        border-radius: 999px;
        padding: 8px 14px;
        display: flex;
        justify-content: space-around;
        align-items: center;
        z-index: 9999;
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.65);
    }
    .nav-item {
        color: #9ca3af;
        text-decoration: none;
        font-size: 0.82rem;
        font-weight: 600;
        padding: 8px 18px;
        border-radius: 999px;
    }
    .nav-item.active {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.28), rgba(5, 150, 105, 0.2));
        border: 1px solid rgba(52, 211, 153, 0.5);
        color: #34d399;
    }
</style>
""", unsafe_allow_html=True)

# 3. Koneksi Database MySQL Railway
db_url = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:BdMeeSqNemxfGJkZvNnZdrptymfRIEqZ@switchyard.proxy.rlwy.net:52044/railway"
)
if db_url.startswith("mysql://"):
    db_url = db_url.replace("mysql://", "mysql+pymysql://", 1)

engine = create_engine(db_url)

@st.cache_data(ttl=30)
def load_data():
    return pd.read_sql("SELECT * FROM data_transaksi", con=engine)

df = load_data()

# 4. Top Bar: Pencarian & Status Mitra
col_search, col_filter, col_status = st.columns([2.2, 1.3, 1.5])
with col_search:
    keyword = st.text_input("Cari", placeholder="🔍 Cari transaksi, mitra, atau produk...", label_visibility="collapsed")
with col_filter:
    if "kategori" in df.columns:
        kategori_list = ["Semua Kategori"] + sorted(df["kategori"].dropna().unique().tolist())
        pilih_kategori = st.selectbox("Kategori", kategori_list, label_visibility="collapsed")
    else:
        pilih_kategori = "Semua Kategori"
with col_status:
    st.markdown("""
    <div style="display:flex; justify-content:flex-end; align-items:center; height:42px;">
        <div class="status-pill">
            <span class="dot-live"></span> Portal Mitra • Online
        </div>
    </div>
    """, unsafe_allow_html=True)

# Filter Data
df_filtered = df.copy()
if pilih_kategori != "Semua Kategori" and "kategori" in df_filtered.columns:
    df_filtered = df_filtered[df_filtered["kategori"] == pilih_kategori]

if keyword:
    mask = df_filtered.astype(str).apply(lambda col: col.str.contains(keyword, case=False, na=False)).any(axis=1)
    df_filtered = df_filtered[mask]

# Hitung KPI
total_trx = len(df_filtered)
jml_kategori = df_filtered["kategori"].nunique() if "kategori" in df_filtered.columns else len(df_filtered.columns)
nilai_col = next((c for c in ["total", "omzet", "pendapatan", "harga_total", "subtotal", "nominal", "harga"] if c in df_filtered.columns), None)
if nilai_col:
    total_nilai = pd.to_numeric(df_filtered[nilai_col], errors="coerce").sum()
    kpi_3_val = f"Rp {total_nilai:,.0f}"
    kpi_3_lbl = f"Total {nilai_col.replace('_', ' ').title()}"
else:
    kpi_3_val = f"{len(df_filtered.columns)} Kolom"
    kpi_3_lbl = "Struktur Data"

# 5. Hero Banner
st.markdown(f"""
<div class="hero-card" id="beranda">
    <div class="hero-title">
        Portal Mitra & Analisis,<br>
        <span class="hero-highlight">Input & Pantau Transaksi Real-Time.</span>
    </div>
    <div class="hero-sub">
        Mitra dapat menambahkan catatan transaksi baru secara langsung atau melihat rekapitulasi performa penjualan terkini.
    </div>
    <div class="kpi-grid">
        <div class="kpi-box">
            <div class="kpi-value">{total_trx:,}</div>
            <div class="kpi-label">Total Transaksi Tercatat</div>
        </div>
        <div class="kpi-box">
            <div class="kpi-value green">{jml_kategori}</div>
            <div class="kpi-label">Kategori Produk Aktif</div>
        </div>
        <div class="kpi-box">
            <div class="kpi-value">{kpi_3_val}</div>
            <div class="kpi-label">{kpi_3_lbl}</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# 6. Tab Utama: Tambah Transaksi Mitra, Grafik, & Katalog
tab_input, tab_grafik, tab_data = st.tabs([
    "➕ Input Transaksi Mitra",
    "📊 Dashboard & Grafik",
    "📑 Riwayat Transaksi"
])

# --- TAB 1: FORM INPUT MITRA ---
with tab_input:
    st.markdown('<div class="section-card" id="input">', unsafe_allow_html=True)
    st.markdown('<div class="section-tag">FORMULIR MITRA</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">Catat Transaksi Baru ke Database</div>', unsafe_allow_html=True)

    # Deteksi kolom tabel secara otomatis (abaikan kolom id auto-increment jika ada)
    input_cols = [c for c in df.columns if c.lower() not in ["id", "index", "unnamed: 0"]]

    with st.form("form_transaksi_mitra", clear_on_submit=True):
        form_values = {}
        cols_ui = st.columns(2)

        for idx, col_name in enumerate(input_cols):
            target_col = cols_ui[idx % 2]
            label_pretty = col_name.replace("_", " ").title()
            dtype = df[col_name].dtype

            with target_col:
                # Jika kolom kategori, kasih pilihan kategori yang sudah ada + opsi baru
                if col_name.lower() == "kategori" and df[col_name].dropna().nunique() > 0:
                    opsi_kat = sorted(df[col_name].dropna().unique().tolist())
                    form_values[col_name] = st.selectbox(f"{label_pretty}", opsi_kat)
                # Jika kolom tanggal
                elif "tanggal" in col_name.lower() or "date" in col_name.lower() or "tgl" in col_name.lower():
                    tgl_val = st.date_input(f"{label_pretty}", value=date.today())
                    form_values[col_name] = str(tgl_val)
                # Jika kolom angka (integer / float)
                elif pd.api.types.is_integer_dtype(dtype):
                    form_values[col_name] = st.number_input(f"{label_pretty}", min_value=0, step=1, value=0)
                elif pd.api.types.is_float_dtype(dtype):
                    form_values[col_name] = st.number_input(f"{label_pretty}", min_value=0.0, step=100.0, value=0.0)
                # Kolom teks biasa
                else:
                    form_values[col_name] = st.text_input(f"{label_pretty}", placeholder=f"Masukkan {label_pretty.lower()}...")

        st.markdown("<br>", unsafe_allow_html=True)
        submitted = st.form_submit_button("💾 Simpan Transaksi Sekarang")

        if submitted:
            try:
                new_row_df = pd.DataFrame([form_values])
                new_row_df.to_sql("data_transaksi", con=engine, if_exists="append", index=False)
                st.cache_data.clear()
                st.success("✅ Berhasil! Data transaksi baru sudah tersimpan ke database dan dashboard diperbarui.")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Gagal menyimpan data: {e}")

    # Fitur Tambahan: Upload Massal CSV dari Mitra
    with st.expander("📤 Atau Upload Banyak Transaksi Sekaligus (File CSV)"):
        st.caption(f"Pastikan urutan/nama kolom file CSV sesuai dengan tabel: `{', '.join(input_cols)}`")
        uploaded_csv = st.file_uploader("Pilih file CSV transaksi", type=["csv"])
        if uploaded_csv is not None:
            df_upload = pd.read_csv(uploaded_csv)
            st.dataframe(df_upload.head(5), use_container_width=True)
            if st.button("🚀 Masukkan Semua Data CSV ke Database"):
                try:
                    df_upload.to_sql("data_transaksi", con=engine, if_exists="append", index=False)
                    st.cache_data.clear()
                    st.success(f"✅ Berhasil menambahkan {len(df_upload)} baris transaksi baru!")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Gagal import CSV: {e}")

    st.markdown('</div>', unsafe_allow_html=True)

# --- TAB 2: DASHBOARD & GRAFIK ---
with tab_grafik:
    c_left, c_right = st.columns([1.4, 1])

    with c_left:
        st.markdown('<div class="section-card" id="grafik">', unsafe_allow_html=True)
        st.markdown('<div class="section-tag">SOROTAN PILIHAN</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-heading">Distribusi Transaksi per Kategori</div>', unsafe_allow_html=True)

        if "kategori" in df_filtered.columns and not df_filtered.empty:
            rekap = (
                df_filtered.groupby("kategori", as_index=False)
                .size()
                .rename(columns={"size": "jumlah_transaksi"})
                .sort_values("jumlah_transaksi", ascending=False)
            )
            fig = px.bar(
                rekap, x="kategori", y="jumlah_transaksi",
                text="jumlah_transaksi", color_discrete_sequence=["#10b981"]
            )
            fig.update_traces(
                marker_line_color="#34d399", marker_line_width=1.2,
                textposition="outside", textfont=dict(color="#f0fdf4", size=12)
            )
            fig.update_layout(
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#d1d5db", family="Plus Jakarta Sans"),
                xaxis=dict(title="", showgrid=False),
                yaxis=dict(title="Jumlah", gridcolor="rgba(255,255,255,0.06)"),
                margin=dict(t=20, b=20, l=10, r=10), height=370
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Data kategori belum tersedia.")
        st.markdown('</div>', unsafe_allow_html=True)

    with c_right:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-tag">PROPORSI</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-heading">Komposisi Persentase</div>', unsafe_allow_html=True)

        alt_col = next((c for c in df_filtered.columns if c not in ["kategori", "id"] and df_filtered[c].nunique() <= 10), "kategori" if "kategori" in df_filtered.columns else None)

        if alt_col and not df_filtered.empty:
            pie_df = df_filtered[alt_col].value_counts().reset_index()
            pie_df.columns = [alt_col, "jumlah"]
            fig_pie = px.pie(
                pie_df, names=alt_col, values="jumlah", hole=0.58,
                color_discrete_sequence=["#10b981", "#34d399", "#059669", "#047857", "#6ee7b7"]
            )
            fig_pie.update_layout(
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#d1d5db", family="Plus Jakarta Sans"),
                margin=dict(t=20, b=20, l=10, r=10), height=370,
                legend=dict(orientation="h", y=-0.15)
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.info("Data proporsi belum tersedia.")
        st.markdown('</div>', unsafe_allow_html=True)

# --- TAB 3: KATALOG DATA & DOWNLOAD ---
with tab_data:
    st.markdown('<div class="section-card" id="katalog">', unsafe_allow_html=True)
    col_t1, col_t2 = st.columns([3, 1])
    with col_t1:
        st.markdown('<div class="section-tag">REKAP DATABASE</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="section-heading">Data Terbaru ({len(df_filtered):,} Baris)</div>', unsafe_allow_html=True)
    with col_t2:
        csv_data = df_filtered.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download CSV",
            data=csv_data,
            file_name="rekap_transaksi_mitra.csv",
            mime="text/csv"
        )

    # Tampilkan data terbaru di urutan paling atas (iloc[::-1])
    st.dataframe(df_filtered.iloc[::-1], use_container_width=True, height=430)
    st.markdown('</div>', unsafe_allow_html=True)

# 7. Floating Bottom Navbar
st.markdown("""
<div class="bottom-nav">
    <a href="#beranda" class="nav-item active">🏠 Ringkasan</a>
    <a href="#input" class="nav-item">➕ Input Mitra</a>
    <a href="#grafik" class="nav-item">📊 Grafik</a>
    <a href="#katalog" class="nav-item">📑 Riwayat</a>
</div>
""", unsafe_allow_html=True)
