"""About this App — who it is for, why we made it, and what it can do (open to everyone, no login needed)."""

import streamlit as st

import data
import ui

st.set_page_config(page_title="About · Birthday Party Mission", page_icon=":material/cake:", layout="wide")
ui.apply()
ui.init_state()

ui.page_title("cake", "About this App", "Birthday Party Mission · Lesson 5 “Happy Birthday Around the World”")

# ---------------------------------------------------------------- summary
with st.container(key="card_about_lead"):
    ui.html('<div style="font-size:1.15rem;line-height:1.7"><b>Birthday Party Mission</b> is a multipage web app for a '
            '45-minute English lesson. Students get a friend\'s birthday party ready by finishing eight learning missions: '
            'they read about birthday customs around the world, learn key words, practice <b>Wh-questions</b> and '
            '<b>ordinal numbers</b>, and write a reply introducing <b>Korean birthday customs</b>.</div>'
            '<div style="color:#6E6E73;margin-top:8px">생일 파티를 준비한다는 상황 속에서 단계별 미션을 해결하며, 마지막에 외국인 친구에게 '
            '한국의 생일 풍습을 소개하는 답장을 쓰는 수업용 앱입니다.</div>')

st.write("")
c1, c2, c3 = st.columns(3)
facts = [
    ("people", "Target learners", "Middle school 2nd grade (Korean EFL)", "중학교 2학년, 영어 학습자"),
    ("calendar", "Lesson", "45 minutes · whole class, individual devices", "45분 수업, 1인 1기기"),
    ("book", "Learning focus", "Grammar (Wh-questions, ordinal numbers) + Writing", "문법 + 쓰기"),
]
for col, (icon, label, text, ko) in zip((c1, c2, c3), facts):
    with col.container(key=f"card_fact_{icon}"):
        ui.html(f'<div class="bp-tile">{ui.icon_svg(icon, 24)}</div>'
                f'<div class="bp-label" style="margin-top:12px">{label.upper()}</div>'
                f'<div style="font-weight:600;font-size:1.02rem">{text}</div>'
                f'<div style="color:#6E6E73;font-size:.88rem;margin-top:2px">{ko}</div>')

# ---------------------------------------------------------------- goals + purpose
st.subheader("Learning goals", anchor=False)
with st.container(key="card_about_goals"):
    ui.html("By the end of the lesson, students will be able to:")
    for i, g in enumerate(data.GOALS, 1):
        ui.html(f'<div style="font-size:1.08rem;margin:6px 0"><b style="color:#C0157A">0{i}.</b> {g}</div>')

st.subheader("Why we made it", anchor=False)
p1, p2 = st.columns(2)
with p1.container(key="card_why_1"):
    st.markdown("**Grammar that leads to writing**")
    st.write("Asking about a birthday (When? What? Why?) and telling the date (July 15th) are the most natural things to "
             "say about this topic. Students practice these forms first and then use them in a real letter to Sofia, "
             "a friend from Mexico.")
    st.caption("문법을 연습한 뒤, 실제 편지 속에서 그 문법을 써 보도록 연결했어요.")
with p2.container(key="card_why_2"):
    st.markdown("**Feedback for every student**")
    st.write("In a class of thirty, the teacher cannot check every answer at once. The app gives each student a hint "
             "after the first mistake and the answer with an explanation after the second, reads every word aloud, "
             "and checks the letter with a writing tutor.")
    st.caption("힌트, 해설, 발음 듣기, 글쓰기 튜터로 학생마다 바로 피드백을 받아요.")

# ---------------------------------------------------------------- missions
st.subheader("Eight missions", anchor=False)
st.caption("왼쪽 메뉴에서 차례대로 진행해요. 미션을 끝내면 파티 아이템을 모아요.")
DESC = {
    "intro": "Look at birthday scenes from Mexico, Korea, and China and guess the common keyword.",
    "reading": "Read and listen to Hajun's birthday story. Tap words for meaning and pronunciation; change the speed; see the Korean translation; read the Bonus Script.",
    "quiz": "Answer O/X, T/F, and multiple-choice questions (easy 2, medium 2, hard 1) and see the evidence sentence.",
    "vocab": "Study 14 flashcards with word and example audio, then play matching, a 60-second spelling game, and context fill-in.",
    "wh": "Learn the word order of Wh-questions, then choose Wh-words, arrange word cards, and fix wrong questions.",
    "ordinal": "Learn ordinal numbers, make birthday sentences, type random birthdays, and build a cake layer by layer.",
    "writing": "Write a 3-part reply to Sofia with a writing tutor, decorate the letter, and post it to the class board.",
    "review": "Fill eight blanks on a big chalkboard to review the lesson and see the finished party.",
}
items = dict(ui.PARTY_ITEMS)
rows = ""
for n, (key, label, _, icon, item) in enumerate(ui.MISSIONS, 1):
    reward = (f'<span class="bp-badge hard" style="display:inline-flex;align-items:center;gap:4px">'
              f'{ui.icon_svg(item, 13)}{items[item]}</span>') if item else ""
    rows += (f'<div style="display:flex;gap:14px;align-items:flex-start;padding:12px 0;border-top:1px solid #EDEDF1">'
             f'<div class="bp-tile" style="width:40px;height:40px;border-radius:12px">{ui.icon_svg(icon, 20)}</div>'
             f'<div style="flex:1"><div style="font-weight:700">{n}. {label} {reward}</div>'
             f'<div style="color:#55555B;font-size:.95rem;margin-top:2px">{DESC[key]}</div></div></div>')
with st.container(key="card_missions"):
    ui.html(rows)

# ---------------------------------------------------------------- features
st.subheader("Features", anchor=False)
FEATURES = [
    ("check", "Hints, then answers", "1st wrong answer → hint, 2nd → answer and explanation."),
    ("gift", "Party items", "Candles, balloons, a cake, and gifts show progress in the sidebar."),
    ("book", "Listen anywhere", "Browser speech reads words, examples, the script, and letters."),
    ("pen", "Writing tutor", "Checks greeting, ordinal dates, because, Wh-questions, word order, and closing."),
    ("board", "Class board", "Letters are saved in a Google Sheet so the whole class can read them."),
    ("spark", "Post-it tips", "On the first login, short tips appear right where they are needed."),
    ("people", "Accounts and admin view", "Students sign up with a nickname; the teacher sees all members at once."),
    ("calendar", "Debug mode", "For the teacher: solve all, complete all, reset, and preview the finished cake."),
]
cols = st.columns(2)
for i, (icon, title, text) in enumerate(FEATURES):
    with cols[i % 2].container(key=f"card_feat_{i}"):
        ui.html(f'<div style="display:flex;gap:14px;align-items:center"><div class="bp-tile">{ui.icon_svg(icon, 22)}</div>'
                f'<div><div style="font-weight:700">{title}</div><div style="color:#55555B;font-size:.94rem">{text}</div></div></div>')

# ---------------------------------------------------------------- how to start + tech
st.subheader("How to start", anchor=False)
with st.container(key="card_start"):
    st.markdown("1. **Sign up** on the Home page with an ID and a nickname (not your real name).\n"
                "2. **Log in.** Post-it tips will show you around on the first visit.\n"
                "3. Open **Mission 1** from the menu on the left and go in order.\n"
                "4. Collect all four party items and finish the chalkboard in the **Wrap-up**.")
    if not st.session_state.get("user"):
        st.page_link("Home.py", label="Go to Log in", icon=":material/login:")

with st.expander("Built with", icon=":material/build:"):
    st.markdown("- **Streamlit** multipage app (deployed on Streamlit Community Cloud) · **GitHub**\n"
                "- **Google Sheets + Google Apps Script** for accounts and the class board\n"
                "- **Web Speech API** for pronunciation and passage audio\n"
                "- **Google Fonts** for letter fonts (Gaegu, Nanum Pen Script, Gowun Dodum, Gowun Batang)")
    st.caption("Designed by Group 2 · Digital Literacy and English Education · Fall 2026")

if st.session_state.get("user"):
    ui.sidebar()
