import streamlit as st
import pandas as pd

def format_rp(angka):
    return f"Rp {int(angka):,}".replace(",", ".")


def dashboard(transaksi):
    total_masuk = sum(
        t["nominal"] for t in transaksi
        if t["jenis"] == "Pemasukan"
    )

    total_keluar = sum(
        t["nominal"] for t in transaksi
        if t["jenis"] == "Pengeluaran"
    )

    saldo = total_masuk - total_keluar

    st.title(":orange[📊 Dashboard Kas]")

    kol1, kol2, kol3 = st.columns(3)

    kol1.metric("💵 Saldo", format_rp(saldo), border=True)
    kol2.metric("📥 Pemasukan", format_rp(total_masuk), border=True)
    kol3.metric("📤 Pengeluaran", format_rp(total_keluar), border=True)

    st.subheader("🧾 Riwayat Transaksi", divider="orange")

    tabel = pd.DataFrame(transaksi)
    st.dataframe(
        tabel,
        use_container_width=True,
        hide_index=True
    )

    return saldo