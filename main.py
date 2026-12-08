import streamlit as st

# Harus menjadi perintah Streamlit pertama pada aplikasi.
st.set_page_config(page_title="KasIbu Sederhana", page_icon="💰", layout="centered")

from modul_login import login
from modul_dashboard import dashboard, format_rp
from modul_transaksi import transaksi
from modul_iuran import iuran_anggota
from modul_arisan import arisan


# Inisialisasi data aplikasi.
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
            "nominal": 1_500_000,
        },
        {
            "tanggal": "2026-11-08",
            "jenis": "Pengeluaran",
            "keterangan": "Snack rapat PKK",
            "nominal": 95_000,
        },
    ]

if "pemenang" not in st.session_state:
    st.session_state.pemenang = None


# Tampilkan halaman login sebelum membuka menu utama.
if not login():
    st.stop()


# Hitung saldo untuk sidebar.
total_masuk = sum(
    item["nominal"]
    for item in st.session_state.transaksi
    if item["jenis"] == "Pemasukan"
)
total_keluar = sum(
    item["nominal"]
    for item in st.session_state.transaksi
    if item["jenis"] == "Pengeluaran"
)
saldo = total_masuk - total_keluar


st.sidebar.title("KasIbu")
st.sidebar.write(f"Halo, **{st.session_state.get('user', 'Pengguna')}**")
menu = st.sidebar.radio(
    "Pilih Halaman:",
    ["Dashboard", "Catat Transaksi", "Iuran Anggota", "Arisan"],
)
st.sidebar.metric("Saldo Kas", format_rp(saldo), border=True)

if st.sidebar.button("Logout", use_container_width=True):
    st.session_state.login = False
    st.session_state.pop("user", None)
    st.rerun()


if menu == "Dashboard":
    dashboard(st.session_state.transaksi)
elif menu == "Catat Transaksi":
    transaksi()
elif menu == "Iuran Anggota":
    iuran_anggota()
elif menu == "Arisan":
    arisan()
