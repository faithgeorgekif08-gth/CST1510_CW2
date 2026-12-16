import streamlit as st

from app_model.session import require_login
from app_model.Theme import apply_theme

st.set_page_config(page_title="Settings", layout="wide")

require_login()

st.title("🎨 Appearance Settings 😌")

st.write("Customize the appearance of Corona Scope.")

# Preset themes
themes = {
    "Light": {
        "background": "#FFFFFF",
        "sidebar": "#F0F2F6",
        "text_colour": "#262730",
        "accent": "#0068C9"
    },

    "Dark": {
        "background": "#0E1117",
        "sidebar": "#161B22",
        "text_colour": "#FAFAFA",
        "accent": "#4C9BE8"
    },

    "Purple": {
        "background": "#F5F0FF",
        "sidebar": "#E6D9FF",
        "text_colour": "#302047",
        "accent": "#8A2BE2"
    },

    "Green": {
        "background": "#F0FFF4",
        "sidebar": "#D9F5E3",
        "text_colour": "#173D27",
        "accent": "#198754"
    },

    "Blue": {
        "background": "#EFF6FF",
        "sidebar": "#DCEBFF",
        "text_colour": "#17365D",
        "accent": "#2563EB"
    }
}

# Choose a theme
selected = st.selectbox(
    "Choose a theme",
    list(themes.keys())
)

if st.button("Apply Theme"):

    for key, colour in themes[selected].items():
        st.session_state[key] = colour

    st.rerun()

st.divider()

st.subheader("Custom Colours")

background = st.color_picker(
    "Background Colour",
    st.session_state.get("background", "#FFFFFF")
)

sidebar = st.color_picker(
    "Sidebar Colour",
    st.session_state.get("sidebar", "#F0F2F6")
)

text_colour = st.color_picker(
    "Text Colour",
    st.session_state.get("text_colour", "#262730")
)

accent = st.color_picker(
    "Button and Accent Colour",
    st.session_state.get("accent", "#0068C9")
)

if st.button("Save Custom Colours"):

    st.session_state["background"] = background
    st.session_state["sidebar"] = sidebar
    st.session_state["text_colour"] = text_colour
    st.session_state["accent"] = accent

    st.success("Your colours have been updated!")

    st.rerun()

st.divider()

if st.button("Reset Colours"):

    for key, value in themes["Light"].items():
        st.session_state[key] = value

    st.rerun()

apply_theme()