"""Mission 6 — Cardinal & ordinal numbers: mini lesson → rules → date sentence → birthday typing → cake game."""

import calendar
import random
import re

import streamlit as st

import data
import ui

ui.setup("ordinal")
ss = st.session_state

WORDS = ["", "first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth",
         "eleventh", "twelfth", "thirteenth", "fourteenth", "fifteenth", "sixteenth", "seventeenth", "eighteenth",
         "nineteenth", "twentieth", "twenty-first", "twenty-second", "twenty-third", "twenty-fourth", "twenty-fifth",
         "twenty-sixth", "twenty-seventh", "twenty-eighth", "twenty-ninth", "thirtieth", "thirty-first"]


def suffix(n: int) -> str:
    return "th" if 11 <= n % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")


def accepted(month: str, d: int) -> set:
    m, s, w = month.lower(), f"{d}{suffix(d)}", WORDS[d]
    return {f"{m} {s}", f"{m} {w}", f"{m} the {s}", f"{m} the {w}", f"the {s} of {m}", f"the {w} of {m}",
            f"{s} of {m}", f"{w} of {m}"}


def clean(t: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[.,!]", "", t.lower())).strip()


def cake_svg(n: int) -> str:
    layers = [(45, 170, 230, 48, "#C0157A"), (68, 124, 184, 44, "#FBE8F2"), (92, 82, 136, 40, "#E86BAE")]
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c}" stroke="#1C1C1E" stroke-width="2"/>'
             if n > i else
             f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" stroke="#C7C7CC" stroke-width="2" stroke-dasharray="6 5"/>'
             for i, (x, y, w, h, c) in enumerate(layers)]
    if n >= 4:
        parts.append('<rect x="154" y="46" width="12" height="34" rx="3" fill="#fff" stroke="#1C1C1E" stroke-width="2"/>'
                     '<path d="M160 22 Q172 38 160 44 Q148 38 160 22Z" fill="#C0157A"/>')
    return ('<svg viewBox="0 0 320 245" style="width:100%;max-width:300px;margin:auto;display:block">'
            '<ellipse cx="160" cy="224" rx="135" ry="11" fill="#E3E3E8"/>' + "".join(parts) + "</svg>")


def slides(key, items, url, title):
    with st.container(key=f"card_{key}"):
        ui.html(f'<div class="bp-label">{title}</div>')
        if url:
            st.video(url)
            return
        ss.setdefault(key, 0)
        i = ss[key]
        ui.html(f'<div style="text-align:center;padding:16px 8px 10px;font-size:1.06rem;line-height:1.7">'
                f'<span class="bp-badge hard">{i + 1} / {len(items)}</span><div style="margin-top:8px">{items[i]}</div></div>')
        a, _, c = st.columns([1, 1, 1])
        if a.button("Previous", key=f"{key}_p", icon=":material/arrow_back:", width="stretch"):
            ss[key] = (i - 1) % len(items); st.rerun()
        if c.button("Next", key=f"{key}_n", icon=":material/arrow_forward:", width="stretch", type="primary"):
            ss[key] = (i + 1) % len(items); st.rerun()


slides("ord_slide", data.ORD_SLIDES, data.ORD_VIDEO_URL, "STEP 1 · MINI LESSON")

with st.container(key="card_ord_rules"):
    ui.html('<div class="bp-label">STEP 2 · RULES</div>')
    ui.html('<table style="width:100%;border-collapse:collapse;font-size:.97rem;line-height:1.8">'
            '<tr><td style="width:150px"><b>규칙 변화 (-th)</b></td><td>대부분 숫자 뒤에 <code>-th</code>: four → <b>fourth (4th)</b>, '
            'six → <b>sixth (6th)</b>, fifteen → <b>fifteenth (15th)</b></td></tr>'
            '<tr><td><b>불규칙·철자 주의</b></td><td>1 → <b>first (1st)</b>, 2 → <b>second (2nd)</b>, 3 → <b>third (3rd)</b><br>'
            '5 → <b>fifth</b>, 8 → <b>eighth</b>, 9 → <b>ninth</b>, 12 → <b>twelfth</b>, 20 → <b>twentieth</b></td></tr>'
            '<tr><td><b>기수 vs 서수</b></td><td>개수·나이 → 기수 (thirteen times) · 날짜·순서 → 서수 (July 15th)</td></tr></table>')

# ---------------------------------------------------------------- date sentence maker
st.subheader("Step 3 · 달과 날짜로 서수 문장 만들기", anchor=False)
ui.postit("ord_maker", "Choose a month and a day. See and hear the birthday sentence.",
          "달과 날짜를 고르면 서수로 된 생일 문장을 보고 들을 수 있어요.")
with st.container(key="card_maker"):
    c0, c1, c2 = st.columns([1.2, 1, 1])
    name = c0.text_input("Name (optional)", placeholder="예: Minji")
    month = c1.selectbox("Month", data.MONTHS, index=4, format_func=lambda m: f"{data.MONTHS.index(m) + 1}월 ({m})")
    max_day = calendar.monthrange(2024, data.MONTHS.index(month) + 1)[1]
    day = c2.selectbox("Day", list(range(1, max_day + 1)), index=14, format_func=lambda d: f"{d}일")
    subject = f"{name.strip()}'s birthday" if name.strip() else "My birthday"
    ui.html(f'<div style="background:#1C1C1E;color:#fff;border-radius:14px;padding:16px 18px;font-size:1.3rem;margin:6px 0 10px">'
            f'{subject} is on <b style="color:#F4A3CB">{month} {WORDS[day]} ({month} {day}{suffix(day)})</b>.</div>')
    ui.speak(f"{subject} is on {month} {WORDS[day]}.")

# ---------------------------------------------------------------- random birthday typing
st.subheader("Step 4 · 랜덤 생일 타이핑", anchor=False)
st.caption("제시된 생일을 영어 서수 표현으로 입력하세요. (예: August fourth 또는 August 4th)")
GOAL = 3
ss.setdefault("ty_n", 0)
ss.setdefault("ty_att", 0)
ss.setdefault("ty_done", False)
if "ty_date" not in ss:
    m = random.randint(1, 12)
    ss.ty_date = (m, random.randint(1, calendar.monthrange(2023, m)[1]))
m, d = ss.ty_date
mname = data.MONTHS[m - 1]
typed_count = sum(1 for k in ss.qs if k.startswith("ordinal_t"))
with st.container(key="card_typing"):
    ui.html(f'<div class="bp-label">BIRTHDAY {min(typed_count + (0 if ss.ty_done else 1), GOAL)} / {GOAL} 이상</div>'
            f'<div style="font-size:2rem;font-weight:700;margin-bottom:6px">{m}월 {d}일</div>')
    typed = st.text_input("Date", key=f"ty_in_{ss.ty_n}", placeholder="영어로 입력하세요", disabled=ss.ty_done,
                          label_visibility="collapsed")
    if not ss.ty_done:
        if st.button("Check", type="primary", key="ty_check"):
            if clean(typed) in accepted(mname, d):
                ui.record(f"ordinal_t{ss.ty_n}", True, ss.ty_att == 0); ss.ty_done = True; ss["_cheer"] = True
            else:
                ss.ty_att += 1
                if ss.ty_att >= 2:
                    ui.record(f"ordinal_t{ss.ty_n}", False, False); ss.ty_done = True
            st.rerun()
        if ss.ty_att == 1:
            st.info(f"Hint: 달은 **{mname}**, 날짜에는 st / nd / rd / th를 붙여요.", icon=":material/lightbulb:")
    else:
        if ss.qs[f"ordinal_t{ss.ty_n}"]["correct"]:
            st.success(f"정답! {mname} {WORDS[d]} / {mname} {d}{suffix(d)}", icon=":material/check_circle:")
        else:
            st.error(f"정답은 **{mname} {d}{suffix(d)}** ({mname} {WORDS[d]})", icon=":material/info:")
        if st.button("다음 생일", icon=":material/arrow_forward:"):
            ss.ty_n += 1
            nm = random.randint(1, 12)
            ss.ty_date = (nm, random.randint(1, calendar.monthrange(2023, nm)[1]))
            ss.ty_att, ss.ty_done = 0, False
            st.rerun()

# ---------------------------------------------------------------- cake game
st.subheader("Step 5 · 서수 케이크 완성하기", anchor=False)
st.caption("문제를 맞힐 때마다 케이크가 한 층씩 올라가요. 마지막 문제를 맞히면 생일 초가 꽂혀요!")
left, right = st.columns([1, 1.3], gap="large")
layers = sum(1 for q in data.CAKE_QUIZ if ss.qs.get(q["id"], {}).get("correct"))
if ui.is_debug():  # preview any stage of the cake, including the finished one
    layers = st.slider(":material/build: Debug · preview cake layers", 0, 4, 4, key="dbg_cake")
with left:
    with st.container(key="card_cake"):
        ui.html(cake_svg(layers))
        st.markdown(f"<div style='text-align:center;font-weight:600'>{'4층 생일 케이크 완성!' if layers >= 4 else f'{layers} / 4 완성'}</div>",
                    unsafe_allow_html=True)
with right:
    for q in data.CAKE_QUIZ:
        ui.ask(q["id"], q["prompt"], q["options"], q["answer"], q["hint"], q["explain"], horizontal=True)

if ui.all_done([q["id"] for q in data.CAKE_QUIZ]) and typed_count >= GOAL:
    ui.complete("ordinal")
    st.success("Ordinal number mission complete! You got the cake.", icon=":material/celebration:")
elif ui.all_done([q["id"] for q in data.CAKE_QUIZ]):
    st.info(f"Step 4 생일 타이핑을 {GOAL}개 이상 해야 미션이 끝나요. (지금 {typed_count}개)", icon=":material/info:")

ui.finish("ordinal")
