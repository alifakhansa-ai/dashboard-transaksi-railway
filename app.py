import os
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

st.set_page_config(page_title="Dashboard Transaksi", layout="wide")
st.title("Dashboard Penjualan & Transaksi")

# Ambil connection string dari Environment Variable Railway (atau fallback ke MySQL Railway)
db_url = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://root:BdMeeSqNemxfGJkZvNnZdrptymfRIEqZ@switchyard.proxy.rlwy.net:52044/railway"
)

if db_url.startswith("mysql://"):
    db_url = db_url.replace("mysql://", "mysql+pymysql://", 1)

engine = create_engine(db_url)

@st.cache_data(ttl=60)
def load_data():
    return pd.read_sql("SELECT * FROM data_transaksi", con=engine)

df = load_data()

# Filter kategori di sidebar jika kolom 'kategori' tersedia
if "kategori" in df.columns:
    kategori_list = ["Semua"] + sorted(df["kategori"].dropna().unique().tolist())
    pilih_kategori = st.sidebar.selectbox("Filter Kategori", kategori_list)
    if pilih_kategori != "Semua":
        df = df[df["kategori"] == pilih_kategori]

# Metrik ringkas
col1, col2 = st.columns(2)
col1.metric("Total Transaksi", f"{len(df):,} baris")
col2.metric("Jumlah Kolom", f"{len(df.columns)}")

# Grafik per kategori jika tersedia
if "kategori" in df.columns:
    rekap = (
        df.groupby("kategori", as_index=False)
        .size()
        .rename(columns={"size": "jumlah_transaksi"})
        .sort_values("jumlah_transaksi", ascending=False)
    )
    fig = px.bar(rekap, x="kategori", y="jumlah_transaksi", title="Jumlah Transaksi per Kategori")
    st.plotly_chart(fig, use_container_width=True)

# Cuplikan data
st.subheader("Cuplikan Data Transaksi")
st.dataframe(df.head(50), use_container_width=True)
