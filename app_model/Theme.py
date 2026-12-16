import streamlit as st


def apply_theme():

    # Default colours
    background = st.session_state.get("background", "#FFFFFF")
    sidebar = st.session_state.get("sidebar", "#F0F2F6")
    text = st.session_state.get("text_colour", "#262730")
    accent = st.session_state.get("accent", "#0068C9")

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-color: {background};
            color: {text};
        }}

        [data-testid="stSidebar"] {{
            background-color: {sidebar};
        }}

        .stApp p,
        .stApp label,
        .stApp h1,
        .stApp h2,
        .stApp h3 {{
            color: {text};
        }}

        .stButton button {{
            background-color: {accent};
            color: white;
            border-radius: 8px;
            border: none;
        }}

        .stButton button:hover {{
            opacity: 0.8;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )