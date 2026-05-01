import streamlit as st

st.set_page_config(page_title="Industrial Safety System", layout="wide")

# ---------- SESSION ----------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------- LOGIN UI ----------
if not st.session_state.logged_in:

    st.markdown("""
        <style>
        .main {
            background-color: #0E1117;
        }
        .login-box {
            background-color: #1c1f26;
            padding: 40px;
            border-radius: 15px;
            text-align: center;
            width: 400px;
            margin: auto;
            margin-top: 100px;
            box-shadow: 0px 0px 20px rgba(0,0,0,0.5);
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown('<div class="login-box">', unsafe_allow_html=True)

    st.title("🔐 Secure Login")
    st.write("Industrial Safety Monitoring System")

    username = st.text_input("👤 Username")
    password = st.text_input("🔑 Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid credentials")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- MAIN APP ----------
else:

    st.sidebar.title("🧭 Navigation")
    st.sidebar.success("Logged in as Admin")

    if st.sidebar.button("🚀 Go to Detection"):
        st.switch_page("pages/1_Detection.py")

    if st.sidebar.button("📊 Dashboard"):
        st.switch_page("pages/2_Dashboard.py")

    if st.sidebar.button("🎥 Live Detection"):
        st.switch_page("pages/4_Live_Detection.py")

    if st.sidebar.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.rerun()

    st.title("🚧 Industrial Safety Monitoring System")
    st.write("Select a module from the sidebar")