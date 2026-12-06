"""Page 1 — Log in / Sign up (Birthday Party Mission)

All member accounts are stored in one Google Sheet (worksheet "users").
The admin account (set in Streamlit Secrets) can see every member at once.

This is a class-project prototype: passwords are stored as plain text on purpose
to keep it simple. Do not use real passwords.
"""

from datetime import datetime
from zoneinfo import ZoneInfo

import pandas as pd
import streamlit as st
from streamlit_gsheets import GSheetsConnection

st.set_page_config(page_title="Birthday Party Mission", page_icon="🎂")

COLUMNS = ["username", "password", "nickname", "created_at", "last_login"]
WORKSHEET = "users"

conn = st.connection("gsheets", type=GSheetsConnection)


# ---------- helpers ----------
def now() -> str:
    return datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y-%m-%d %H:%M")


def clean(value) -> str:
    """Turn sheet values into plain text (e.g. 1234.0 -> '1234', NaN -> '')."""
    if pd.isna(value):
        return ""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value).strip()


def load_users() -> pd.DataFrame:
    df = conn.read(worksheet=WORKSHEET, ttl=0)
    df = df.dropna(how="all")
    for col in COLUMNS:
        if col not in df.columns:
            df[col] = ""
    df = df[COLUMNS]
    return df.apply(lambda col: col.map(clean))


def save_users(df: pd.DataFrame) -> None:
    conn.update(worksheet=WORKSHEET, data=df)


def is_admin_login(username: str, password: str) -> bool:
    admin = st.secrets.get("admin", {})
    return username == admin.get("username") and password == admin.get("password")


# ---------- session state ----------
st.session_state.setdefault("user", None)       # logged-in member's username
st.session_state.setdefault("nickname", None)
st.session_state.setdefault("is_admin", False)


def log_out():
    st.session_state.user = None
    st.session_state.nickname = None
    st.session_state.is_admin = False


# ---------- page ----------
st.title("🎂 Birthday Party Mission")
st.caption("Lesson 5 · Happy Birthday Around the World")

# Already logged in
if st.session_state.user:
    if st.session_state.is_admin:
        st.success("Logged in as **admin**.")
    else:
        st.success(f"Welcome, **{st.session_state.nickname}**! Let's start the party mission.")
    st.button("Log out", on_click=log_out)

    # Admin view: every member in one table
    if st.session_state.is_admin:
        st.divider()
        st.subheader("👀 Admin · All members")
        try:
            users = load_users()
        except Exception as e:
            st.error(f"Could not read the Google Sheet: {e}")
            st.stop()

        today = now()[:10]
        c1, c2 = st.columns(2)
        c1.metric("Total members", len(users))
        c2.metric("Logged in today", int(users["last_login"].str.startswith(today).sum()))

        st.dataframe(users, width="stretch", hide_index=True)
        if st.button("🔄 Refresh"):
            st.rerun()
    st.stop()

# Not logged in: Log in / Sign up tabs
tab_login, tab_signup = st.tabs(["Log in", "Sign up"])

with tab_login:
    with st.form("login_form"):
        username = st.text_input("ID")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log in", width="stretch")

    if submitted:
        username = username.strip()
        if is_admin_login(username, password):
            st.session_state.user = username
            st.session_state.nickname = "Admin"
            st.session_state.is_admin = True
            st.rerun()

        try:
            users = load_users()
        except Exception as e:
            st.error(f"Could not read the Google Sheet: {e}")
            st.stop()

        match = users[(users["username"] == username) & (users["password"] == password)]
        if match.empty:
            st.error("Wrong ID or password.")
        else:
            idx = match.index[0]
            users.loc[idx, "last_login"] = now()
            save_users(users)
            st.session_state.user = username
            st.session_state.nickname = users.loc[idx, "nickname"] or username
            st.session_state.is_admin = False
            st.rerun()

with tab_signup:
    st.caption("Use a nickname, not your real name. 실명 대신 닉네임을 써 주세요.")
    with st.form("signup_form", clear_on_submit=True):
        new_id = st.text_input("ID")
        new_nick = st.text_input("Nickname")
        new_pw = st.text_input("Password", type="password")
        new_pw2 = st.text_input("Confirm password", type="password")
        created = st.form_submit_button("Sign up", width="stretch")

    if created:
        new_id, new_nick = new_id.strip(), new_nick.strip()
        if not new_id or not new_nick or not new_pw:
            st.error("Please fill in every box.")
        elif new_pw != new_pw2:
            st.error("The two passwords are different.")
        elif new_id == st.secrets.get("admin", {}).get("username"):
            st.error("This ID cannot be used.")
        else:
            try:
                users = load_users()
            except Exception as e:
                st.error(f"Could not read the Google Sheet: {e}")
                st.stop()

            if new_id in users["username"].values:
                st.error("This ID is already taken.")
            else:
                new_row = pd.DataFrame([{
                    "username": new_id,
                    "password": new_pw,
                    "nickname": new_nick,
                    "created_at": now(),
                    "last_login": "",
                }])
                save_users(pd.concat([users, new_row], ignore_index=True))
                st.success("Sign-up complete! Go to the **Log in** tab.")
