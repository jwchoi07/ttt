"""Home — Log in / Sign up, welcome, admin view.

Members are stored in one Google Sheet (tab "users") through an Apps Script web app.
Class-project prototype: passwords are plain text on purpose. Do not use real passwords.
"""

from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st

import sheet
import ui

st.set_page_config(page_title="Birthday Party Mission", page_icon=":material/cake:", layout="wide")
ui.apply()
ui.init_state()
ss = st.session_state


def now() -> str:
    return datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y-%m-%d %H:%M")


def start_tips():
    ss.tips_on = True
    ss.tips_seen = set()


if not sheet.SHEET_URL:
    st.error("sheet_url is missing in Streamlit Secrets.", icon=":material/error:")
    st.stop()

# ================================================================ logged in
if ss.user:
    ui.sidebar()
    ui.page_title("cake", "Birthday Party Mission", "Lesson 5 · Happy Birthday Around the World")

    if ss.is_admin:
        with st.container(key="card_admin"):
            ui.html('<div class="bp-label">ADMIN</div>')
            st.subheader("All members", anchor=False)
            try:
                users = sheet.load("users")
            except Exception as e:
                st.error(f"Could not read the Google Sheet: {e}", icon=":material/error:")
                st.stop()
            today = now()[:10]
            m1, m2 = st.columns(2)
            m1.metric("Total members", len(users))
            m2.metric("Logged in today", int(users["last_login"].str.startswith(today).sum()))
            st.dataframe(users, width="stretch", hide_index=True)
            st.button("Refresh", icon=":material/refresh:")
        st.stop()

    with st.container(key="card_welcome"):
        st.subheader(f"Hi, {ss.nickname}!", anchor=False)
        st.write("Your friend's birthday party is coming. Finish 7 missions and collect 4 party items.")
        st.caption("미션 7개를 끝내고 파티 아이템 4개를 모아 생일 파티를 완성해요.")
        c1, c2, _ = st.columns([1.2, 1.2, 2])
        if c1.button("Start Mission 1", icon=":material/flag:", type="primary", width="stretch"):
            st.switch_page(ui.MISSIONS[0][2])
        c2.button("How to use", icon=":material/sticky_note_2:", on_click=start_tips, width="stretch")
    ui.postit("home_start", "Start here! Missions open from the left menu, one by one.",
              "여기서 시작해요. 왼쪽 메뉴에서 미션을 차례로 열 수 있어요.")

    st.write("")
    cols = st.columns(4)
    got = ui.items_earned()
    for col, (key, label) in zip(cols, ui.PARTY_ITEMS):
        with col.container(key=f"card_item_{key}"):
            ui.html(f'<div class="bp-tile" style="{"" if key in got else "background:#F2F2F4;color:#C7C7CC"}">'
                    f'{ui.icon_svg(key, 24)}</div><div style="margin-top:8px;font-weight:600">{label}</div>'
                    f'<div style="color:#6E6E73;font-size:.85rem">{"Collected" if key in got else "Not yet"}</div>')
    st.stop()

# ================================================================ logged out
left, right = st.columns([1.05, 1], gap="large", vertical_alignment="center")

with left:
    ui.html(
        '<div class="bp-hero">'
        f'<div class="bp-tile">{ui.icon_svg("cake", 24)}</div>'
        '<h1>Birthday Party<br><em>Mission</em></h1>'
        '<p>Get ready for a friend\'s birthday party by finishing English missions. '
        'Lesson 5 · Happy Birthday Around the World.</p>'
        '<div class="bp-chips">'
        f'<div class="bp-chip"><span>{ui.icon_svg("book", 16)}</span>Reading</div>'
        f'<div class="bp-chip"><span>{ui.icon_svg("question", 16)}</span>Grammar</div>'
        f'<div class="bp-chip"><span>{ui.icon_svg("pen", 16)}</span>Writing</div>'
        f'<div class="bp-chip"><span>{ui.icon_svg("gift", 16)}</span>4 party items</div>'
        '</div></div>'
    )

with right:
    with st.container(key="card_auth"):
        tab_login, tab_signup = st.tabs([":material/login: Log in", ":material/person_add: Sign up"])

        with tab_login:
            with st.form("login_form", border=False):
                username = st.text_input("ID")
                password = st.text_input("Password", type="password")
                submitted = st.form_submit_button("Log in", type="primary", width="stretch")

            if submitted:
                username = username.strip()
                if sheet.ADMIN and username == sheet.ADMIN.get("username") and password == sheet.ADMIN.get("password"):
                    ss.update(user=username, nickname="Admin", is_admin=True)
                    st.rerun()
                try:
                    users = sheet.load("users")
                except Exception as e:
                    st.error(f"Could not read the Google Sheet: {e}", icon=":material/error:")
                    st.stop()
                match = users[(users["username"] == username) & (users["password"] == password)]
                if match.empty:
                    st.error("Wrong ID or password.", icon=":material/error:")
                else:
                    first_login = match.iloc[0]["last_login"] == ""
                    try:
                        sheet.send({"action": "login", "username": username, "time": now()})
                    except Exception:
                        pass
                    ss.update(user=username, nickname=match.iloc[0]["nickname"] or username, is_admin=False)
                    if first_login:
                        start_tips()
                    st.rerun()

        with tab_signup:
            st.caption("Use a nickname, not your real name. 실명 대신 닉네임을 써 주세요.")
            with st.form("signup_form", clear_on_submit=True, border=False):
                new_id = st.text_input("ID")
                new_nick = st.text_input("Nickname")
                new_pw = st.text_input("Password", type="password")
                new_pw2 = st.text_input("Confirm password", type="password")
                created = st.form_submit_button("Sign up", type="primary", width="stretch")

            if created:
                new_id, new_nick = new_id.strip(), new_nick.strip()
                if not new_id or not new_nick or not new_pw:
                    st.error("Please fill in every box.", icon=":material/error:")
                elif new_pw != new_pw2:
                    st.error("The two passwords are different.", icon=":material/error:")
                elif new_id == sheet.ADMIN.get("username"):
                    st.error("This ID cannot be used.", icon=":material/error:")
                else:
                    try:
                        result = sheet.send({"action": "signup", "username": new_id, "password": new_pw,
                                             "nickname": new_nick, "created_at": now()})
                    except Exception as e:
                        st.error(f"Could not save to the Google Sheet: {e}", icon=":material/error:")
                        st.stop()
                    if result.get("ok"):
                        st.success("Sign-up complete. Now log in.", icon=":material/check_circle:")
                    elif result.get("error") == "taken":
                        st.error("This ID is already taken.", icon=":material/error:")
                    else:
                        st.error(f"Sign-up failed: {result.get('error')}", icon=":material/error:")
