import os
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

# 1. Konfigurasi Halaman
st.set_page_config(
    page_title="Dashboard Transaksi & Penjualan",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Custom CSS: Tema Dark Emerald Glassmorphism
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    /* Latar Utama Gelap Kehijauan */
    .stApp {
        background: radial-gradient(circle at 15% 15%, #0d2b1e 0%, #06100c 45%, #040a07 100%);
        color: #f0fdf4;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Sembunyikan Elemen Bawaan Streamlit */
    header[data-testid="stHeader"] {background: transparent;}
    #MainMenu, footer {visibility: hidden;}
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 6.5rem;
        max-width: 1200px;
    }

    /* Status Pill di Pojok Kanan Atas */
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

    /* Hero Card Utama */
    .hero-card {
        background: linear-gradient(145deg, rgba(16, 36, 27, 0.85), rgba(8, 20, 15, 0.92));
        border: 1px solid rgba(52, 211, 153, 0.22);
        border-radius: 26px;
        padding: 2rem 2.2rem;
        margin-bottom: 1.5rem;
