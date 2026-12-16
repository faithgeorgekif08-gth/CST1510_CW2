"""
    6_profile.py - to change a profile page for the user.
"""


import streamlit as st
import bcrypt

from app_model.db import connect_database
from app_model.session import require_login
from app_model.Theme import apply_theme
from pathlib import Path
from PIL import Image

st.set_page_config(page_title="My Profile", layout="wide")

require_login()

apply_theme()

st.title("👤 My Profile")


# Get current username
username = st.session_state["username"]


# Connect to database
conn = connect_database()

cur = conn.cursor()

cur.execute(
    "SELECT id, username, role FROM users WHERE username = ?",
    (username,)
)

user = cur.fetchone()

if user:


    # 1. CREATE PICTURE PATH
    PICTURE_FOLDER = Path(__file__).resolve().parent.parent / "DATA" / "profile_pictures"

    PICTURE_FOLDER.mkdir(parents=True, exist_ok=True)

    picture_path = PICTURE_FOLDER / f"user_{user[0]}.png"


    # 2. PROFILE HEADER
    col1, col2 = st.columns([1, 3])

    with col1:
        if picture_path.exists():
            st.image(str(picture_path), width=130)
        else:
            st.write("👤")

    with col2:
        st.title(user[1])
        st.caption(f"Account Role: {user[2]}")

    st.divider()

    #3. ACCOUNT INFO
    st.subheader("Account Information")

    st.write("**User ID:**", user[0])

    st.write("**Username:**", user[1])

    st.write("**Role:**", user[2])

    st.success("Your account is active.")

    st.divider()

    # PROFILE PICTURE UPLOAD

    st.subheader("📸 Profile Picture")

    # Create picture folder
    PICTURE_FOLDER = Path("DATA/profile_pictures")
    PICTURE_FOLDER.mkdir(parents=True, exist_ok=True)

    # Create a unique filename for each user
    picture_path = PICTURE_FOLDER / f"user_{user[0]}.png"

    # Display existing picture
    if picture_path.exists():

        st.image(
            str(picture_path),
            width=180,
            caption="Your Profile Picture"
        )

    else:

        st.info("You haven't uploaded a profile picture yet.")

    # Upload picture
    uploaded_picture = st.file_uploader(
        "Upload a profile picture",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_picture is not None:

        try:

            image = Image.open(uploaded_picture)

            # Convert to RGB
            image = image.convert("RGB")

            # Resize image
            image.thumbnail((500, 500))

            # Save image
            image.save(picture_path, format="PNG")

            st.success("Profile picture updated successfully!")

            st.rerun()

        except Exception:
            st.error("Unable to upload this image. Please try another one.")

    # Remove picture
    if picture_path.exists():

        if st.button("Remove Profile Picture"):

            picture_path.unlink()

            st.success("Profile picture removed.")

            st.rerun()

    # CHANGE PASSWORD

    st.subheader("🔐 Change Password")

    with st.form("change_password"):

        old_password = st.text_input(
            "Current Password",
            type="password"
        )

        new_password = st.text_input(
            "New Password",
            type="password"
        )

        confirm_password = st.text_input(
            "Confirm New Password",
            type="password"
        )

        submitted = st.form_submit_button("Update Password")

    if submitted:

        cur.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,)
        )

        stored_hash = cur.fetchone()[0]

        # Verify old password
        valid = bcrypt.checkpw(
            old_password.encode("utf-8"),
            stored_hash.encode("utf-8")
        )

        if not valid:

            st.error("Your current password is incorrect.")

        elif len(new_password) < 8:

            st.error("Your new password must contain at least 8 characters.")

        elif new_password != confirm_password:

            st.error("The new passwords do not match.")

        elif old_password == new_password:

            st.error("Your new password must be different.")

        else:

            # Hash new password
            new_hash = bcrypt.hashpw(
                new_password.encode("utf-8"),
                bcrypt.gensalt()
            ).decode("utf-8")

            # Update database
            cur.execute(
                "UPDATE users SET password_hash = ? WHERE username = ?",
                (new_hash, username)
            )

            conn.commit()

            st.success("Your password has been updated successfully!")

else:

    st.error("User account could not be found.")

conn.close()