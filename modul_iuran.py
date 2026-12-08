from datetime import date

import streamlit as st

IURAN = 150_000


def format_rp(angka):
    return f"Rp {int(angka):,}".replace(",", ".")


def iuran_anggota():
    st.title("Iuran Anggota")
    st.write(f"Tarif iuran: **{format_rp(IURAN)}**")

    anggota = st.session_state.anggota
    if not anggota:
        st.info("Belum ada data anggota.")
        return

    jumlah_lunas = sum(1 for ibu in anggota if ibu["lunas"])
    st.progress(jumlah_lunas / len(anggota), text="Iuran terkumpul")

    for index, ibu in enumerate(anggota):
        with st.container(border=True):
            kol_nama, kol_status, kol_tombol = st.columns([3, 2, 2])
            kol_nama.write(f"**{ibu['nama']}**")

            if ibu["lunas"]:
                kol_status.success("Lunas")
            else:
                kol_status.warning("Belum Lunas")
                if kol_tombol.button("Tandai Lunas", key=f"lunas_{index}"):
                    ibu["lunas"] = True
                    st.session_state.transaksi.append(
                        {
                            "tanggal": date.today().isoformat(),
                            "jenis": "Pemasukan",
                            "keterangan": f"Iuran {ibu['nama']}",
                            "nominal": IURAN,
                        }
                    )
                    st.rerun()
