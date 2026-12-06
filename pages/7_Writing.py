"""Mission 7 — Writing: read Sofia's letter, write a 3-part reply with a tutor, choose paper/ink/font, post to the class board."""

import html as htmlmod
import re
from datetime import datetime
from zoneinfo import ZoneInfo

import streamlit as st

import data
import sheet
import ui

ui.setup("writing")
ss = st.session_state
ss.setdefault("draft", {})  # survives page changes (widget values do not)


def keep(field: str):
    """Copy a widget's value into the saved draft."""
    ss.draft[field] = ss[f"w_{field}"]


MONTHS = "|".join(data.MONTHS)
ORD_WORDS = ("first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|thirteenth|fourteenth|"
             "fifteenth|sixteenth|seventeenth|eighteenth|nineteenth|twentieth|twenty-\\w+|thirtieth|thirty-first")
FONT_CSS = ("<link href='https://fonts.googleapis.com/css2?family=Gaegu&family=Nanum+Pen+Script&family=Gowun+Dodum"
            "&family=Gowun+Batang&display=swap' rel='stylesheet'>")


# ---------------------------------------------------------------- tutor
def tutor_check(intro: str, body: str, concl: str):
    full = f"{intro} {body} {concl}".strip()
    if not full:
        return [("tip", "아직 작성된 문장이 없어요! 도입 칸에 <code>Dear Sofia, Hi! My birthday is on ...</code> 부터 적어볼까요?")]
    out, low = [], full.lower()
    out.append(("good", "<b>인사 통과!</b> Dear로 편지를 시작했어요.") if low.startswith("dear")
               else ("tip", "<b>인사 제안:</b> 도입을 <code>Dear Sofia,</code>로 시작해 보세요."))
    bad = [b for b in re.findall(r"\b\d*(?:1th|2th|3th|1nd|1rd|2st|2rd|3st|3nd)\b", low) if not re.fullmatch(r"\d*1[123]th", b)]
    if bad:
        out.append(("tip", f"<b>서수 철자 확인:</b> <code>{bad[0]}</code> → 1st, 2nd, 3rd (11th, 12th, 13th)로 써요."))
    elif re.search(rf"\b({MONTHS})\s+(\d{{1,2}}(st|nd|rd|th)|{ORD_WORDS})\b", full, re.I):
        out.append(("good", "<b>서수 날짜 표현 통과!</b> 달 이름과 서수 날짜를 정확하게 썼어요."))
    else:
        out.append(("tip", "<b>날짜 수정 제안:</b> 생일 날짜는 <code>July 15th</code> 또는 <code>May 3rd</code>처럼 <b>달 + 서수</b>로 적어주세요!"))
    out.append(("good", "<b>이유 설명(because) 통과!</b> 풍습의 이유를 잘 연결했어요.") if re.search(r"\bbecause\b", low)
               else ("tip", "<b>이유 보완 제안:</b> 본론에 <code>because</code>를 넣어 한국 생일 풍습의 이유를 설명해 보세요!"))
    if re.search(r"\b(when|what|why|where|who|how)\b[^.!?]*\?", low):
        out.append(("good", "<b>의문사 질문 통과!</b> Sofia에게 묻는 질문과 물음표(?)가 잘 쓰였어요."))
    else:
        out.append(("tip", "<b>질문 추가 제안:</b> 마무리에 <code>What do you eat on your birthday?</code> 처럼 의문사 질문을 넣어보세요!"))
    wo = re.search(r"\b(what|where|when|why|how)\s+(you|he|she|they|we|people)\s+(eat|do|celebrate|like|have|go|live|want)\b", low)
    if wo:
        out.append(("tip", f"<b>어순 확인:</b> <code>{wo.group(0)}</code> → 의문사 뒤에 do/does를 넣어요."))
    if re.search(r"(^|\s)i(\s|')", full):
        out.append(("tip", "<b>대문자 확인:</b> 나를 뜻하는 <code>I</code>는 항상 대문자로 써요."))
    out.append(("good", "<b>끝인사 통과!</b>") if re.search(r"(your friend|love|best wishes|take care)", low)
               else ("tip", "<b>끝인사 제안:</b> 마지막에 <code>Your friend, 이름</code>을 써 보세요."))
    return out


def letter_card(text: str, font: str, paper: str, color: str, who: str = "", height: int = 230) -> str:
    _, stack, size = data.FONTS.get(font, data.FONTS["손글씨체"])
    bg = data.PAPERS.get(paper, data.PAPERS["메모지"])
    ink = data.INK_COLORS.get(color, "#1C1C1E")
    head = (f'<div style="font:600 12px -apple-system,sans-serif;color:#6E6E73;margin-bottom:4px">{htmlmod.escape(who)}</div>'
            if who else "")
    return (f'<div style="background:{bg};border:1px solid #E3E3E8;border-radius:14px;padding:14px 18px;height:{height}px;'
            f'overflow:auto;box-sizing:border-box">{head}<div style="font-family:{stack};font-size:{size};line-height:30px;'
            f'color:{ink}">{htmlmod.escape(text).replace(chr(10), "<br>")}</div></div>')


def frame(inner: str, height: int):
    ui.embed(f"<html><head>{FONT_CSS}</head><body style='margin:0;background:transparent'>{inner}</body></html>",
                    height)


# ---------------------------------------------------------------- 1. letter
st.subheader("Sofia(멕시코 친구)의 편지", anchor=False)
with st.container(key="card_sofia"):
    ui.html(f'<div style="font-size:1.05rem;line-height:1.8">{htmlmod.escape(data.FRIEND_LETTER).replace(chr(10), "<br>")}</div>')
    ui.speak(data.FRIEND_LETTER.replace("\n", " "), label="Listen", rate_control=True)

# ---------------------------------------------------------------- 2. write + tutor
st.subheader("답장 쓰기", anchor=False)
ui.postit("write_tutor", "Write in three parts. Use the tutor on the right and press '내 글 검사받기' anytime.",
          "도입·본론·마무리 순서로 써요. 오른쪽 튜터의 팁을 보고 '내 글 검사받기'를 눌러 보세요.")
left, right = st.columns([1.35, 1], gap="large")
with left:
    with st.container(key="card_write"):
        for key, label, ph in data.STRUCTURE:
            widget = st.text_area if key == "body" else st.text_input
            extra = {"height": 120} if key == "body" else {}
            widget(label, value=ss.draft.get(key, ""), key=f"w_{key}", placeholder=ph,
                   on_change=keep, args=(key,), **extra)
with right:
    with st.container(key="card_tutor"):
        ui.html('<div class="bp-label">글쓰기 튜터</div>')
        bubbles = ss.get("tutor_bubbles") or [("tip", f"<b>{t}:</b><br>{x}") for t, x in data.TUTOR_TIPS]
        ui.html("".join(f'<div class="bp-bubble {k}">{m}</div>' for k, m in bubbles))
        c1, c2 = st.columns([1.4, 1])
        if c1.button("내 글 검사받기", type="primary", icon=":material/spellcheck:", width="stretch"):
            ss.tutor_bubbles = tutor_check(ss.get("w_intro", ""), ss.get("w_body", ""), ss.get("w_conclusion", ""))
            st.rerun()
        if ss.get("tutor_bubbles") and c2.button("팁 보기", width="stretch"):
            ss.tutor_bubbles = None
            st.rerun()

# ---------------------------------------------------------------- 3. paper style + preview
st.subheader("편지지 꾸미기", anchor=False)
with st.container(key="card_style"):
    s1, s2, s3, s4 = st.columns(4)
    def pick(label, options, field, col):
        cur = ss.draft.get(field, options[0])
        return col.selectbox(label, options, index=options.index(cur) if cur in options else 0,
                             key=f"w_{field}", on_change=keep, args=(field,))
    writer = s1.text_input("작성자 이름", value=ss.draft.get("name", ss.nickname or ""), key="w_name",
                           on_change=keep, args=("name",))
    paper = pick("편지지", list(data.PAPERS), "paper", s2)
    color = pick("글씨 색", list(data.INK_COLORS), "color", s3)
    font = pick("글씨체", list(data.FONTS), "font", s4)
    text = "\n".join(t for t in (ss.get("w_intro", "").strip(), ss.get("w_body", "").strip(),
                                 ss.get("w_conclusion", "").strip()) if t)
    frame(letter_card(text or "Your reply will appear here.", font, paper, color, f"{writer}의 답장", height=220), 226)
    if st.button("게시판에 올리기", type="primary", icon=":material/push_pin:", disabled=not text):
        try:
            res = sheet.send({"action": "post_letter", "nickname": writer or ss.nickname, "letter": text, "font": font,
                              "paper": paper, "color": color,
                              "created_at": datetime.now(ZoneInfo("Asia/Seoul")).strftime("%Y-%m-%d %H:%M")})
            if res.get("ok"):
                for k in ("intro", "body", "conclusion"):
                    ss.pop(f"w_{k}", None)
                    ss.draft.pop(k, None)
                ss.tutor_bubbles = None
                ss["_posted"] = True
                st.rerun()
            st.error(f"Could not post: {res.get('error')}", icon=":material/error:")
        except Exception as e:
            st.error(f"Could not post to the Google Sheet: {e}", icon=":material/error:")
if ss.pop("_posted", False):
    ui.complete("writing")
    st.success("게시판에 올렸어요! 선물(Gifts) 아이템을 얻었어요.", icon=":material/celebration:")

# ---------------------------------------------------------------- 4. board
st.subheader("우리 반 생일 답장 게시판", anchor=False)
if st.button("새로고침", icon=":material/refresh:"):
    st.rerun()
try:
    posts = sheet.load("letters")
    rows = list(posts.iloc[::-1].itertuples()) if not posts.empty else []
except Exception:
    rows = None
    st.info("게시판을 쓰려면 Apps Script를 새 버전으로 다시 배포해야 해요.", icon=":material/info:")
if rows is not None:
    cards = ([letter_card(r.letter, r.font, r.paper, r.color, f"{r.nickname} · {r.created_at}") for r in rows] if rows else
             [letter_card(data.EXAMPLE_POST["letter"], data.EXAMPLE_POST["font"], data.EXAMPLE_POST["paper"],
                          data.EXAMPLE_POST["color"], data.EXAMPLE_POST["nickname"] + "'s reply to Sofia")])
    n_rows = (len(cards) + 1) // 2
    frame('<div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px">'
          + "".join(f"<div>{c}</div>" for c in cards) + "</div>", n_rows * 244 + 8)

ui.finish("writing")
