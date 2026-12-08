import pandas as pd
import streamlit as st


def format_rp(angka):
    return f"Rp {int(angka):,}".replace(",", ".")


def dashboard(transaksi):
    total_masuk = sum(
        item["nominal"] for item in transaksi if item["jenis"] == "Pemasukan"
    )
    total_keluar = sum(
        item["nominal"] for item in transaksi if item["jenis"] == "Pengeluaran"
    )
    saldo = total_masuk - total_keluar

    st.title("Dashboard Kas")
    kol1, kol2, kol3 = st.columns(3)
    kol1.metric("Saldo", format_rp(saldo), border=True)
    kol2.metric("Pemasukan", format_rp(total_masuk), border=True)
    kol3.metric("Pengeluaran", format_rp(total_keluar), border=True)

    st.subheader("Riwayat Transaksi", divider="orange")
    if transaksi:
        tabel = pd.DataFrame(transaksi)
        st.dataframe(tabel, use_container_width=True, hide_index=True)
    else:
        st.info("Belum ada transaksi.")

    return saldo
