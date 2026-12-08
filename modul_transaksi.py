import streamlit as st


def transaksi():
    st.title("Catat Transaksi Kas")

    with st.form("form_transaksi"):
        tanggal = st.date_input("Tanggal")
        jenis = st.selectbox("Jenis Transaksi", ["Pemasukan", "Pengeluaran"])
        keterangan = st.text_input("Keterangan")
        nominal = st.number_input("Nominal", min_value=0, step=1000)
        simpan = st.form_submit_button("Simpan", type="primary")

    if simpan:
        if not keterangan.strip() or nominal <= 0:
            st.error("Lengkapi keterangan dan masukkan nominal lebih dari 0!")
        else:
            st.session_state.transaksi.append(
                {
                    "tanggal": tanggal.isoformat(),
                    "jenis": jenis,
                    "keterangan": keterangan.strip(),
                    "nominal": int(nominal),
                }
            )
            st.success("Transaksi berhasil disimpan!")
            st.rerun()

    st.subheader("Riwayat Transaksi")
    if st.session_state.transaksi:
        st.dataframe(
            st.session_state.transaksi,
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("Belum ada transaksi.")
