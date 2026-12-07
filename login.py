import streamlit as st

USERS = {
    "admin": "12345",
    "bendahara": "kas2026"
}

def login():
    if "login" not in st.session_state:
        st.session_state.login = False

    if not st.session_state.login:
        st.title(":orange[🔐 Login KasIbu]")
        st.caption("Silakan masuk untuk mengelola kas.")

        with st.form("form_login"):
            user = st.text_input("Username")
            pw = st.text_input("Password", type="password")

            masuk = st.form_submit_button(
                "🔓 Masuk",
                type="primary",
                use_container_width=True
            )

        if masuk:
            if USERS.get(user) == pw:
                st.session_state.login = True
                st.session_state.user = user
                st.rerun()
            else:
                st.error("Username atau password salah!")

        return False

    return True