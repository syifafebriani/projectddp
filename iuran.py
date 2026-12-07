import streamlit as st
from datetime import date

IURAN = 150000

def format_rp(angka):
    return f"Rp {int(angka):,}".replace(",", ".")


def iuran_anggota():
    st.title(":orange[👩 Iuran Anggota]")

    st.write(f"Tarif iuran: **{format_rp(IURAN)}**")

    anggota = st.session_state.anggota

    if anggota:
        jumlah_lunas = sum(a["lunas"] for a in anggota)

        st.progress(
            jumlah_lunas / len(anggota),
            text="Iuran terkumpul"
        )

    for i, ibu in enumerate(anggota):
        with st.container(border=True):

            kol_nama, kol_status, kol_tombol = st.columns([3, 2, 2])

            kol_nama.write(f"**{ibu['nama']}**")

            if ibu["lunas"]:
                kol_status.success("✅ Lunas")

            else:
                kol_status.warning("⏳ Belum")

                if kol_tombol.button(
                    "Tandai Lunas",
                    key=f"lunas_{i}"
                ):
                    st.session_state.anggota[i]["lunas"] = True

                    st.session_state.transaksi.append({
                        "tanggal": str(date.today()),
                        "jenis": "Pemasukan",
                        "keterangan": f"Iuran {ibu['nama']}",
                        "nominal": IURAN
                    })

                    st.rerun()