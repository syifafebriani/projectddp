import streamlit as st
from datetime import date

def transaksi():
    st.title(":orange[📒 Catat Transaksi]")

    with st.form("form_transaksi", clear_on_submit=True):

        jenis = st.radio(
            "Jenis",
            ["Pemasukan", "Pengeluaran"],
            horizontal=True
        )

        keterangan = st.text_input(
            "Keterangan",
            placeholder="Contoh: Beli galon"
        )

        nominal = st.number_input(
            "Nominal (Rp)",
            min_value=1000,
            step=5000,
            value=25000
        )

        simpan = st.form_submit_button(
            "💾 Simpan",
            type="primary",
            use_container_width=True
        )

    if simpan:
        if keterangan.strip() == "":
            st.error("Keterangan jangan kosong!")
        else:
            st.session_state.transaksi.append({
                "tanggal": str(date.today()),
                "jenis": jenis,
                "keterangan": keterangan,
                "nominal": int(nominal)
            })

            st.success("Transaksi berhasil disimpan!")
            st.rerun()