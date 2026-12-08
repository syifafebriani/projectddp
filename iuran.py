import streamlit as st
from datetime import date


def iuran():
    st.title(":orange[👥 Iuran Anggota]")

    # Nominal iuran per anggota
    nominal_iuran = st.number_input(
        "Nominal iuran per anggota (Rp)",
        min_value=0,
        value=50000,
        step=5000
    )

    anggota = st.session_state.anggota
    jumlah_lunas = sum(1 for a in anggota if a["lunas"])
    jumlah_belum = len(anggota) - jumlah_lunas

    kol1, kol2 = st.columns(2)
    kol1.metric("✅ Sudah lunas", f"{jumlah_lunas} orang", border=True)
    kol2.metric("⏳ Belum lunas", f"{jumlah_belum} orang", border=True)

    st.subheader("📋 Daftar Anggota", divider="orange")

    for a in anggota:
        kol_nama, kol_status = st.columns([3, 2])
        kol_nama.write(a["nama"])

        if a["lunas"]:
            kol_status.success("Lunas")
        elif kol_status.button("Tandai lunas", key=f"lunas_{a['nama']}"):
            a["lunas"] = True
            # Catat otomatis sebagai pemasukan kas
            st.session_state.transaksi.append({
                "tanggal": str(date.today()),
                "jenis": "Pemasukan",
                "keterangan": f"Iuran {a['nama']}",
                "nominal": nominal_iuran
            })
            st.rerun()