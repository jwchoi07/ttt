"""Page 1 — Log in / Sign up (Birthday Party Mission)

All member accounts are stored in one Google Sheet (tab "users"),
reached through a Google Apps Script web app (URL in Streamlit Secrets).
The admin account (also in Secrets) can see every member at once.

This is a class-project prototype: passwords are stored as plain text on purpose
to keep it simple. Do not use real passwords.
"""

from datetime import datetime
from zoneinfo import ZoneInfo

import pandas as pd
import requests
import streamlit as st

st.set_page_config(page_title="Birthday Party Mission", page_icon="🎂")

COLUMNS = ["username", "password", "nickname", "created_at", "last_login"]
try:
    SHEET_URL = st.secrets.get("sheet_url", "")
    ADMIN = st.secrets.get("admin", {})
except Exception:  # no secrets file at all
    SHEET_URL, ADMIN = "", {}


# ---------- Google Sheet (via Apps Script) ----------
def load_users() -> pd.DataFrame:
    res = requests.get(SHEET_URL, timeout=15)
    res.raise_for_status()
    df = pd.DataFrame(res.json(), columns=COLUMNS)
    return df.fillna("").astype(str)


def send(payload: dict) -> dict:
    res = requests.post(SHEET_URL, json=payload, timeout=15)
    res.raise_for_status()
    return res.json()


def now() -> str:
    return datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y-%m-%d %H:%M")


def is_admin_login(username: str, password: str) -> bool:
    return bool(ADMIN) and username == ADMIN.get("username") and password == ADMIN.get("password")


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

if not SHEET_URL:
    st.error("sheet_url is missing in Streamlit Secrets.")
    st.stop()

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
            try:
                send({"action": "login", "username": username, "time": now()})
            except Exception:
                pass  # logging the time is not essential
            st.session_state.user = username
            st.session_state.nickname = match.iloc[0]["nickname"] or username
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
        elif new_id == ADMIN.get("username"):
            st.error("This ID cannot be used.")
        else:
            try:
                result = send({
                    "action": "signup",
                    "username": new_id,
                    "password": new_pw,
                    "nickname": new_nick,
                    "created_at": now(),
                })
            except Exception as e:
                st.error(f"Could not save to the Google Sheet: {e}")
                st.stop()

            if result.get("ok"):
                st.success("Sign-up complete! Go to the **Log in** tab.")
            elif result.get("error") == "taken":
                st.error("This ID is already taken.")
            else:
                st.error(f"Sign-up failed: {result.get('error')}")
                    "last_login": "",
                }])
                save_users(pd.concat([users, new_row], ignore_index=True))
                st.success("Sign-up complete! Go to the **Log in** tab.")
