import streamlit as st

# IMPORT 5 MODUL
from login import login
from dashboard import dashboard, format_rp
from transaksi import transaksi
from iuran import iuran_anggota
from arisan import arisan

from datetime import date

# ------------------------------------------------
# PENGATURAN HALAMAN
# ------------------------------------------------
st.set_page_config(
    page_title="KasIbu Sederhana",
    page_icon="💰",
    layout="centered"
)

# ------------------------------------------------
# DATA AWAL
# ------------------------------------------------
if "anggota" not in st.session_state:
    st.session_state.anggota = [
        {"nama": "Ibu Siti", "lunas": True, "menang": False},
        {"nama": "Ibu Ratna", "lunas": False, "menang": False},
        {"nama": "Ibu Sri", "lunas": False, "menang": False},
        {"nama": "Ibu Endang", "lunas": True, "menang": False},
        {"nama": "Ibu Yati", "lunas": False, "menang": False},
    ]

if "transaksi" not in st.session_state:
    st.session_state.transaksi = [
        {
            "tanggal": "2026-11-01",
            "jenis": "Pemasukan",
            "keterangan": "Saldo bulan lalu",
            "nominal": 1500000
        },
        {
            "tanggal": "2026-11-08",
            "jenis": "Pengeluaran",
            "keterangan": "Snack rapat PKK",
            "nominal": 95000
        },
    ]

if "pemenang" not in st.session_state:
    st.session_state.pemenang = None

# ------------------------------------------------
# LOGIN
# ------------------------------------------------
if not login():
    st.stop()

# ------------------------------------------------
# HITUNG SALDO
# ------------------------------------------------
total_masuk = sum(
    t["nominal"]
    for t in st.session_state.transaksi
    if t["jenis"] == "Pemasukan"
)

total_keluar = sum(
    t["nominal"]
    for t in st.session_state.transaksi
    if t["jenis"] == "Pengeluaran"
)

saldo = total_masuk - total_keluar

# ------------------------------------------------
# SIDEBAR
# ------------------------------------------------
st.sidebar.title("💰 KasIbu")
st.sidebar.write(f"Halo, **{st.session_state.user}** 👋")

menu = st.sidebar.radio(
    "Pilih Halaman:",
    [
        "Dashboard",
        "Catat Transaksi",
        "Iuran Anggota",
        "Arisan"
    ]
)

st.sidebar.metric(
    "Saldo Kas",
    format_rp(saldo),
    border=True
)

if st.sidebar.button("🚪 Logout", use_container_width=True):
    st.session_state.login = False
    st.rerun()

# ------------------------------------------------
# PEMANGGILAN MODUL
# ------------------------------------------------
if menu == "Dashboard":
    dashboard(st.session_state.transaksi)

elif menu == "Catat Transaksi":
    transaksi()

elif menu == "Iuran Anggota":
    iuran()

elif menu == "Arisan":
    arisan()