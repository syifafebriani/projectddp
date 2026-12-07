import streamlit as st
import random

def arisan():
    st.title(":orange[🎰 Kocok Arisan]")

    kandidat = []

    for ibu in st.session_state.anggota:
        if not ibu["menang"]:
            kandidat.append(ibu)

    st.write(
        f"Sisa peserta: **{len(kandidat)}** "
        f"dari {len(st.session_state.anggota)} ibu"
    )

    if len(kandidat) > 0:

        if st.button("🎰 Kocok Sekarang!", type="primary"):

            pemenang = random.choice(kandidat)
            pemenang["menang"] = True

            st.session_state.pemenang = pemenang["nama"]

            st.rerun()

        if st.session_state.get("pemenang"):
            st.header(
                f"🎉 Pemenang: :orange[{st.session_state.pemenang}]",
                divider="rainbow"
            )
            st.balloons()

    else:
        st.info("Semua anggota sudah menang!")

    if st.button("🔄 Reset Putaran"):
        for ibu in st.session_state.anggota:
            ibu["menang"] = False

        st.session_state.pemenang = None
        st.rerun()