import os
from datetime import date
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine, text

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="Portal Mitra Teh Ndeso & Dashboard",
    page_icon="🍵",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Custom CSS: Dark Emerald Glassmorphism (Teh Ndeso Edition)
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
        max-width: 1220px;
    }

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

    .hero-card {
        background: linear-gradient(145deg, rgba(16, 36, 27, 0.85), rgba(8, 20, 15, 0.92));
        border: 1px solid rgba(52, 211, 153, 0.22);
        border-radius: 26px;
        padding: 2rem 2.2rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.45);
    }
    .brand-badge {
        background: rgba(16, 185, 129, 0.18);
        border: 1px solid rgba(52, 211, 153, 0.45);
        color: #34d399;
        padding: 5px 14px;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 700;
        display: inline-block;
        margin-bottom: 10px;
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
        font-size: 1.65rem;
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
        font-size: 1.28rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }

    .menu-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(52, 211, 153, 0.22);
        border-radius: 18px;
        padding: 1.1rem 1.3rem;
        margin-bottom: 12px;
        transition: all 0.2s ease;
    }
    .menu-card:hover {
        border-color: #10b981;
        background: rgba(16, 185, 129, 0.08);
    }

    div[data-baseweb="input"] > div, div[data-baseweb="select"] > div {
        background-color: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(52, 211, 153, 0.25) !important;
        border-radius: 14px !important;
        color: #ffffff !important;
    }
    input { color: #ffffff !important; }
    label { color: #d1d5db !important; font-weight: 600 !important; }

    [data-testid="stForm"] {
        background: rgba(16, 36, 27, 0.55);
        border: 1px solid rgba(52, 211, 153, 0.25);
        border-radius: 20px;
        padding: 1.5rem;
        margin-bottom: 1.2rem;
    }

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

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(10, 25, 18, 0.85);
        padding: 8px 12px;
        border-radius: 999px;
        border: 1px solid rgba(52, 211, 153, 0.25);
        width: fit-content;
        flex-wrap: wrap;
        margin-bottom: 1.2rem;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 999px;
        padding: 8px 18px;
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

    .bottom-nav {
        position: fixed;
        bottom: 16px;
        left: 50%;
        transform: translateX(-50%);
        width: 92%;
        max-width: 760px;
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
        padding: 8px 16px;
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

with engine.begin() as conn:
    conn.execute(text("""
        CREATE TABLE IF NOT EXISTS daftar_menu (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nama_menu VARCHAR(255) NOT NULL,
            kategori VARCHAR(100) NOT NULL,
            harga DOUBLE DEFAULT 0
        )
    """))

@st.cache_data(ttl=20)
def load_data():
    df_trx = pd.read_sql("SELECT * FROM data_transaksi", con=engine)
    df_mn = pd.read_sql("SELECT * FROM daftar_menu", con=engine)
    return df_trx, df_mn

df, df_menu_db = load_data()

# 4. Deteksi Otomatis Nama Kolom Penting
def find_col(candidates):
    for cand in candidates:
        for col in df.columns:
            if cand in col.lower():
                return col
    return None

col_produk = find_col(["produk", "menu", "item", "barang", "nama_minuman", "nama"])
col_qty = find_col(["qty", "jumlah", "kuantitas", "terjual", "pcs", "cup"])
col_uang = find_col(["total", "pendapatan", "omzet", "subtotal", "nominal", "harga_total", "harga"])
col_harga_satuan = find_col(["harga_satuan", "harga"])
col_tgl = find_col(["tanggal", "tgl", "date", "waktu", "created"])

semua_menu_dict = {}
if col_produk and not df.empty:
    for _, r in df.iterrows():
        nm = str(r[col_produk]).strip()
        if nm and nm.lower() != "nan":
            kat = str(r["kategori"]) if "kategori" in df.columns and pd.notna(r["kategori"]) else "Teh Ndeso"
            hrg = float(pd.to_numeric(r[col_harga_satuan], errors="coerce")) if col_harga_satuan and pd.notna(r[col_harga_satuan]) else 0.0
            if nm not in semua_menu_dict:
                semua_menu_dict[nm] = {"kategori": kat, "harga": hrg}

if not df_menu_db.empty:
    for _, r in df_menu_db.iterrows():
        nm = str(r["nama_menu"]).strip()
        if nm:
            semua_menu_dict[nm] = {
                "kategori": str(r["kategori"]),
                "harga": float(r["harga"]) if pd.notna(r["harga"]) else 0.0
            }

semua_kategori_set = set(["Original", "Ndheso Tea Aromatik", "Sweet Creamy Series", "Coffee Series", "Fruit Tea Series", "Macchiato Series", "Soda Series"])
if "kategori" in df.columns:
    semua_kategori_set.update(df["kategori"].dropna().astype(str).tolist())
if not df_menu_db.empty:
    semua_kategori_set.update(df_menu_db["kategori"].dropna().astype(str).tolist())

# 5. Top Bar: Pencarian & Filter Kategori
col_search, col_filter, col_status = st.columns([2.2, 1.3, 1.5])
with col_search:
    keyword = st.text_input("Cari", placeholder="🔍 Cari varian Teh Ndeso, kategori, atau tanggal...", label_visibility="collapsed")
with col_filter:
    kategori_list = ["Semua Kategori"] + sorted(list(semua_kategori_set))
    pilih_kategori = st.selectbox("Kategori", kategori_list, label_visibility="collapsed")
with col_status:
    st.markdown("""
    <div style="display:flex; justify-content:flex-end; align-items:center; height:42px;">
        <div class="status-pill">
            <span class="dot-live"></span> Mitra Teh Ndeso • Live
        </div>
    </div>
    """, unsafe_allow_html=True)

df_filtered = df.copy()
if pilih_kategori != "Semua Kategori" and "kategori" in df_filtered.columns:
    df_filtered = df_filtered[df_filtered["kategori"] == pilih_kategori]

if keyword:
    mask = df_filtered.astype(str).apply(lambda col: col.str.contains(keyword, case=False, na=False)).any(axis=1)
    df_filtered = df_filtered[mask]

total_trx = len(df_filtered)
jml_varian = len(semua_menu_dict)

if col_uang:
    total_pendapatan = pd.to_numeric(df_filtered[col_uang], errors="coerce").sum()
    kpi_3_val = f"Rp {total_pendapatan:,.0f}"
    kpi_3_lbl = "Total Pendapatan"
else:
    kpi_3_val = f"{len(df_filtered.columns)} Kolom"
    kpi_3_lbl = "Atribut Data"

# 6. Hero Card Teh Ndeso
st.markdown(f"""
<div class="hero-card" id="beranda">
    <div class="brand-badge">🍵 PORTAL KEMITRAAN TEH NDESO</div>
    <div class="hero-title">
        Kelola Menu & Penjualan Mitra,<br>
        <span class="hero-highlight">Pantau Performa & Tren Real-Time.</span>
    </div>
    <div class="hero-sub">
        Tambahkan varian menu baru Teh Ndeso, impor file Excel penjualan, dan pantau grafik pendapatan bulanan secara langsung.
    </div>
    <div class="kpi-grid">
        <div class="kpi-box">
            <div class="kpi-value">{total_trx:,}</div>
            <div class="kpi-label">Total Transaksi Tercatat</div>
        </div>
        <div class="kpi-box">
            <div class="kpi-value green">{jml_varian}</div>
            <div class="kpi-label">Total Varian Menu Aktif</div>
        </div>
        <div class="kpi-box">
            <div class="kpi-value">{kpi_3_val}</div>
            <div class="kpi-label">{kpi_3_lbl}</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# 7. Tab Navigasi Utama
tab_grafik, tab_menu, tab_input, tab_data = st.tabs([
    "📊 Dashboard & Grafik",
    "🍵 Input & Daftar Menu",
    "➕ Input / Import Excel",
    "📑 Riwayat Data"
])

# --- TAB 1: DASHBOARD & 3 GRAFIK UTAMA ---
with tab_grafik:
    st.markdown('<div class="section-card" id="grafik">', unsafe_allow_html=True)
    st.markdown('<div class="section-tag">PERFORMA WAKTU</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">📈 Tren Pendapatan Bulanan</div>', unsafe_allow_html=True)

    if col_tgl and not df_filtered.empty:
        df_trend = df_filtered.copy()
        df_trend["_dt"] = pd.to_datetime(df_trend[col_tgl], errors="coerce")
        df_trend = df_trend.dropna(subset=["_dt"])

        if not df_trend.empty:
            df_trend["bulan"] = df_trend["_dt"].dt.to_period("M").astype(str)
            if col_uang:
                df_trend["_nilai"] = pd.to_numeric(df_trend[col_uang], errors="coerce").fillna(0)
                rekap_bln = df_trend.groupby("bulan", as_index=False)["_nilai"].sum().sort_values("bulan")
                y_col_trend = "_nilai"
                y_label_trend = "Pendapatan (Rp)"
            else:
                rekap_bln = df_trend.groupby("bulan", as_index=False).size().rename(columns={"size": "jumlah"}).sort_values("bulan")
                y_col_trend = "jumlah"
                y_label_trend = "Jumlah Transaksi"

            fig_trend = px.area(
                rekap_bln, x="bulan", y=y_col_trend,
                markers=True, color_discrete_sequence=["#10b981"]
            )
            fig_trend.update_traces(
                line=dict(width=3, color="#34d399"),
                marker=dict(size=8, color="#10b981", line=dict(width=2, color="#ffffff")),
                fillcolor="rgba(16, 185, 129, 0.18)"
            )
            fig_trend.update_layout(
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#d1d5db", family="Plus Jakarta Sans"),
                xaxis=dict(title="Bulan", showgrid=False),
                yaxis=dict(title=y_label_trend, gridcolor="rgba(255,255,255,0.06)"),
                margin=dict(t=15, b=15, l=10, r=10), height=320
            )
            st.plotly_chart(fig_trend, use_container_width=True)
        else:
            st.info("Format tanggal belum terbaca untuk membuat grafik tren bulanan.")
    else:
        st.info("Kolom tanggal tidak ditemukan pada data transaksi.")
    st.markdown('</div>', unsafe_allow_html=True)

    c_top10, c_kat = st.columns([1.2, 1])

    with c_top10:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-tag">PRODUK UNGGULAN</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-heading">🏆 10 Produk dengan Penjualan Tertinggi</div>', unsafe_allow_html=True)

        if col_produk and not df_filtered.empty:
            df_prod = df_filtered.copy()
            if col_qty:
                df_prod["_qty"] = pd.to_numeric(df_prod[col_qty], errors="coerce").fillna(1)
                top10 = (
                    df_prod.groupby(col_produk, as_index=False)["_qty"]
                    .sum()
                    .rename(columns={"_qty": "total_terjual"})
                    .sort_values("total_terjual", ascending=False)
                    .head(10)
                    .sort_values("total_terjual", ascending=True)
                )
            else:
                top10 = (
                    df_prod.groupby(col_produk, as_index=False)
                    .size()
                    .rename(columns={"size": "total_terjual"})
                    .sort_values("total_terjual", ascending=False)
                    .head(10)
                    .sort_values("total_terjual", ascending=True)
                )

            fig_top10 = px.bar(
                top10, x="total_terjual", y=col_produk,
                orientation="h", text="total_terjual",
                color_discrete_sequence=["#10b981"]
            )
            fig_top10.update_traces(
                marker_line_color="#34d399", marker_line_width=1,
                textposition="outside", textfont=dict(color="#f0fdf4", size=11)
            )
            fig_top10.update_layout(
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#d1d5db", family="Plus Jakarta Sans"),
                xaxis=dict(title="Jumlah Terjual", gridcolor="rgba(255,255,255,0.06)"),
                yaxis=dict(title="", showgrid=False),
                margin=dict(t=10, b=10, l=10, r=35), height=390
            )
            st.plotly_chart(fig_top10, use_container_width=True)
        else:
            st.info("Kolom nama produk tidak ditemukan.")
        st.markdown('</div>', unsafe_allow_html=True)

    with c_kat:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-tag">SOROTAN KATEGORI</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-heading">📊 Jumlah Transaksi per Kategori</div>', unsafe_allow_html=True)

        if "kategori" in df_filtered.columns and not df_filtered.empty:
            rekap_kat = (
                df_filtered.groupby("kategori", as_index=False)
                .size()
                .rename(columns={"size": "jumlah_transaksi"})
                .sort_values("jumlah_transaksi", ascending=False)
            )
            fig_kat = px.bar(
                rekap_kat, x="kategori", y="jumlah_transaksi",
                text="jumlah_transaksi", color_discrete_sequence=["#34d399"]
            )
            fig_kat.update_traces(
                marker_line_color="#10b981", marker_line_width=1.2,
                textposition="outside", textfont=dict(color="#f0fdf4", size=11)
            )
            fig_kat.update_layout(
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#d1d5db", family="Plus Jakarta Sans"),
                xaxis=dict(title="", showgrid=False),
                yaxis=dict(title="Transaksi", gridcolor="rgba(255,255,255,0.06)"),
                margin=dict(t=10, b=10, l=10, r=10), height=390
            )
            st.plotly_chart(fig_kat, use_container_width=True)
        else:
            st.info("Data kategori belum tersedia.")
        st.markdown('</div>', unsafe_allow_html=True)

# --- TAB 2: INPUT & DAFTAR MENU TEH NDESO ---
with tab_menu:
    st.markdown('<div class="section-card" id="menu">', unsafe_allow_html=True)
    st.markdown('<div class="section-tag">MANAJEMEN MENU</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">➕ Tambah Menu Penjualan Baru Teh Ndeso</div>', unsafe_allow_html=True)

    with st.form("form_tambah_menu", clear_on_submit=True):
        cm1, cm2, cm3 = st.columns([1.5, 1.2, 1])
        with cm1:
            nama_menu_baru = st.text_input("Nama Varian Menu", placeholder="Contoh: Es Teh Kampul Madu")
        with cm2:
            pilih_kat_menu = st.selectbox("Kategori Menu", sorted(list(semua_kategori_set)) + ["+ Kategori Baru"])
            kat_baru_input = st.text_input("Jika Kategori Baru, ketik di sini:", placeholder="Opsional...")
        with cm3:
            harga_menu_baru = st.number_input("Harga Jual (Rp)", min_value=0, step=500, value=5000)

        simpan_menu_btn = st.form_submit_button("🍵 Simpan Menu Baru ke Katalog")
        if simpan_menu_btn:
            if not nama_menu_baru.strip():
                st.warning("⚠️ Nama varian menu tidak boleh kosong.")
            else:
                kat_final = kat_baru_input.strip() if (pilih_kat_menu == "+ Kategori Baru" and kat_baru_input.strip()) else pilih_kat_menu
                if kat_final == "+ Kategori Baru":
                    kat_final = "Teh Ndeso"
                try:
                    new_menu_df = pd.DataFrame([{
                        "nama_menu": nama_menu_baru.strip(),
                        "kategori": kat_final,
                        "harga": float(harga_menu_baru)
                    }])
                    new_menu_df.to_sql("daftar_menu", con=engine, if_exists="append", index=False)
                    st.cache_data.clear()
                    st.success(f"✅ Menu '{nama_menu_baru.strip()}' berhasil ditambahkan!")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Gagal menyimpan menu: {e}")

    st.markdown('<div class="section-tag" style="margin-top:1.5rem;">KATALOG AKTIF</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-heading">🍵 Daftar Semua Menu Teh Ndeso ({len(semua_menu_dict)} Varian)</div>', unsafe_allow_html=True)

    freq_map = {}
    if col_produk and not df.empty:
        freq_map = df[col_produk].value_counts().to_dict()

    sorted_menus = sorted(semua_menu_dict.items(), key=lambda x: freq_map.get(x[0], 0), reverse=True)
    cols_menu = st.columns(3)
    for idx, (m_name, m_info) in enumerate(sorted_menus):
        c_box = cols_menu[idx % 3]
        jml_order = freq_map.get(m_name, 0)
        hrg_disp = f"Rp {m_info['harga']:,.0f}" if m_info["harga"] > 0 else "Harga fleksibel"
        badge_baru = "<span style='background:rgba(16,185,129,0.25); color:#34d399; padding:2px 8px; border-radius:999px; font-size:0.7rem; margin-left:6px;'>BARU</span>" if jml_order == 0 else ""

        with c_box:
            st.markdown(f"""
            <div class="menu-card">
                <div style="color:#34d399; font-size:0.75rem; font-weight:700; text-transform:uppercase;">{m_info['kategori']}{badge_baru}</div>
                <div style="color:#ffffff; font-size:1.05rem; font-weight:700; margin:4px 0;">{m_name}</div>
                <div style="display:flex; justify-content:space-between; color:#9ca3af; font-size:0.85rem; margin-top:8px;">
                    <span>{hrg_disp}</span>
                    <span style="color:#10b981; font-weight:600;">{jml_order}x terjual</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# --- TAB 3: INPUT SATUAN & IMPORT FILE EXCEL / CSV ---
with tab_input:
    st.markdown('<div class="section-card" id="input">', unsafe_allow_html=True)
    st.markdown('<div class="section-tag">IMPOR DATA MASSAL</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">📂 Upload File Excel (.xlsx) atau CSV Baru</div>', unsafe_allow_html=True)

    input_cols = [c for c in df.columns if c.lower() not in ["id", "index", "unnamed: 0"]]
    st.caption(f"Pastikan nama kolom di Excel sesuai dengan database saat ini: `{', '.join(input_cols)}`")

    uploaded_file = st.file_uploader("Pilih file Excel (.xlsx / .xls) atau CSV", type=["xlsx", "xls", "csv"])
    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith(".csv"):
                df_upload = pd.read_csv(uploaded_file)
            else:
                df_upload = pd.read_excel(uploaded_file)

            st.write(f"Pratinjau Data Baru (**{len(df_upload):,} baris**, **{len(df_upload.columns)} kolom**):")
            st.dataframe(df_upload.head(5), use_container_width=True)

            mode_simpan = st.radio(
                "Pilih cara menyimpan ke database:",
                [
                    "➕ Tambahkan ke data yang sudah ada (Append)",
                    "🔄 Ganti / Timpa seluruh data transaksi lama dengan file ini (Replace)"
                ]
            )

            if st.button("🚀 Proses & Simpan Data Excel ke Database"):
                if "Replace" in mode_simpan:
                    df_upload.to_sql("data_transaksi", con=engine, if_exists="replace", index=False)
                    msg_sukses = f"✅ Seluruh data transaksi berhasil DIGANTI dengan {len(df_upload):,} baris baru!"
                else:
                    df_upload.to_sql("data_transaksi", con=engine, if_exists="append", index=False)
                    msg_sukses = f"✅ Berhasil MENAMBAHKAN {len(df_upload):,} baris transaksi baru!"

                st.cache_data.clear()
                st.success(msg_sukses)
                st.rerun()
        except Exception as e:
            st.error(f"❌ Gagal membaca atau menyimpan file Excel: {e}")

    st.markdown("<hr style='border-color:rgba(255,255,255,0.1); margin: 1.8rem 0;'>", unsafe_allow_html=True)
    st.markdown('<div class="section-tag">FORMULIR SATUAN</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">➕ Catat 1 Transaksi Penjualan Teh Ndeso</div>', unsafe_allow_html=True)

    daftar_nama_menu = sorted(list(semua_menu_dict.keys()))
    selected_menu_prefill = None
    if col_produk and daftar_nama_menu:
        selected_menu_prefill = st.selectbox("Pilih Menu yang Terjual (Otomatis isi kategori & harga):", daftar_nama_menu)

    with st.form("form_transaksi_mitra", clear_on_submit=True):
        form_values = {}
        cols_ui = st.columns(2)

        default_kat = semua_menu_dict[selected_menu_prefill]["kategori"] if selected_menu_prefill else "Original"
        default_hrg = semua_menu_dict[selected_menu_prefill]["harga"] if selected_menu_prefill else 0.0

        for idx, col_name in enumerate(input_cols):
            target_col = cols_ui[idx % 2]
            label_pretty = col_name.replace("_", " ").title()
            dtype = df[col_name].dtype

            with target_col:
                if col_produk and col_name == col_produk and selected_menu_prefill:
                    form_values[col_name] = st.text_input(f"{label_pretty}", value=selected_menu_prefill)
                elif col_name.lower() == "kategori":
                    opsi_kat = sorted(list(semua_kategori_set))
                    idx_kat = opsi_kat.index(default_kat) if default_kat in opsi_kat else 0
                    form_values[col_name] = st.selectbox(f"{label_pretty}", opsi_kat, index=idx_kat)
                elif "tanggal" in col_name.lower() or "date" in col_name.lower() or "tgl" in col_name.lower():
                    tgl_val = st.date_input(f"{label_pretty}", value=date.today())
                    form_values[col_name] = str(tgl_val)
                elif col_harga_satuan and col_name == col_harga_satuan and default_hrg > 0:
                    if pd.api.types.is_integer_dtype(dtype):
                        form_values[col_name] = st.number_input(f"{label_pretty}", min_value=0, step=500, value=int(default_hrg))
                    else:
                        form_values[col_name] = st.number_input(f"{label_pretty}", min_value=0.0, step=500.0, value=float(default_hrg))
                elif pd.api.types.is_integer_dtype(dtype):
                    form_values[col_name] = st.number_input(f"{label_pretty}", min_value=0, step=1, value=1 if "qty" in col_name.lower() or "jumlah" in col_name.lower() else 0)
                elif pd.api.types.is_float_dtype(dtype):
                    form_values[col_name] = st.number_input(f"{label_pretty}", min_value=0.0, step=500.0, value=0.0)
                else:
                    form_values[col_name] = st.text_input(f"{label_pretty}", placeholder=f"Masukkan {label_pretty.lower()}...")

        st.markdown("<br>", unsafe_allow_html=True)
        submitted = st.form_submit_button("💾 Simpan Transaksi Teh Ndeso")

        if submitted:
            try:
                new_row_df = pd.DataFrame([form_values])
                new_row_df.to_sql("data_transaksi", con=engine, if_exists="append", index=False)
                st.cache_data.clear()
                st.success("✅ Transaksi berhasil disimpan!")
                st.rerun()
            except Exception as e:
                st.error(f"❌ Gagal menyimpan data: {e}")

    st.markdown('</div>', unsafe_allow_html=True)

# --- TAB 4: RIWAYAT DATA & DOWNLOAD ---
with tab_data:
    st.markdown('<div class="section-card" id="katalog">', unsafe_allow_html=True)
    col_t1, col_t2 = st.columns([3, 1])
    with col_t1:
        st.markdown('<div class="section-tag">REKAP DATABASE</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="section-heading">Riwayat Transaksi ({len(df_filtered):,} Baris)</div>', unsafe_allow_html=True)
    with col_t2:
        csv_data = df_filtered.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download CSV",
            data=csv_data,
            file_name="laporan_penjualan_teh_ndeso.csv",
            mime="text/csv"
        )

    st.dataframe(df_filtered.iloc[::-1], use_container_width=True, height=430)
    st.markdown('</div>', unsafe_allow_html=True)

# 8. Floating Bottom Navbar
st.markdown("""
<div class="bottom-nav">
    <a href="#beranda" class="nav-item active">🏠 Ringkasan</a>
    <a href="#grafik" class="nav-item">📊 Analitik</a>
    <a href="#menu" class="nav-item">🍵 Input Menu</a>
    <a href="#input" class="nav-item">📂 Import Excel</a>
</div>
""", unsafe_allow_html=True)
