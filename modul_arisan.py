import random

import streamlit as st


def arisan():
    st.title("Kocok Arisan")
    anggota = st.session_state.anggota
    kandidat = [ibu for ibu in anggota if not ibu["menang"]]

    st.write(f"Sisa peserta: {len(kandidat)} dari {len(anggota)} anggota")

    if kandidat:
        if st.button("Kocok Sekarang", type="primary"):
            pemenang = random.choice(kandidat)
            pemenang["menang"] = True
            st.session_state.pemenang = pemenang["nama"]
            st.rerun()

        if st.session_state.get("pemenang"):
            st.header(
                f"Pemenang: {st.session_state.pemenang}", divider="rainbow"
            )
            st.balloons()
    else:
        st.info("Semua anggota sudah menang!")

    if st.button("Reset Putaran"):
        for ibu in anggota:
            ibu["menang"] = False
        st.session_state.pemenang = None
        st.rerun()
