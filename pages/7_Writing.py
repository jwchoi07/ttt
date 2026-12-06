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
             "fifteenth|sixteenth|seventeenth|eighteenth|nineteenth|twentieth|twenty-first|twenty-second|twenty-third|"
             "twenty-fourth|twenty-fifth|twenty-sixth|twenty-seventh|twenty-eighth|twenty-ninth|thirtieth|thirty-first")
BAD_ORD_WORDS = {"oneth": "first", "twoth": "second", "threeth": "third", "fiveth": "fifth", "eightth": "eighth",
                 "nineth": "ninth", "twelveth": "twelfth", "twentyth": "twentieth", "thirtyth": "thirtieth",
                 "twenty-oneth": "twenty-first", "twenty-twoth": "twenty-second", "twenty-threeth": "twenty-third",
                 "twenty-fiveth": "twenty-fifth", "twenty-nineth": "twenty-ninth", "thirty-oneth": "thirty-first",
                 "fristh": "first", "secondth": "second", "thirdth": "third", "fourthth": "fourth"}
TYPOS = {"becuse": "because", "becase": "because", "beacause": "because", "bacause": "because", "becouse": "because",
         "beacuse": "because", "brithday": "birthday", "birtday": "birthday", "bithday": "birthday", "birth day": "birthday",
         "seeweed": "seaweed", "seaweeds soup": "seaweed soup", "frend": "friend", "freind": "friend",
         "hapy": "happy", "celebrat ": "celebrate ", "wat ": "what ", "wich": "which", "thier": "their"}
SUBJ = r"(?:i|you|he|she|it|we|they|people|koreans|mexicans|your\s+\w+|my\s+\w+)"
BASE_VERBS = "eat|celebrate|like|have|make|give|sing|wear|go|want|live|cook|drink|get|do|play|visit|remember|open|blow|say"
S_VERBS = "eats|celebrates|likes|has|makes|gives|sings|wears|goes|wants|lives|cooks|drinks|gets|does|plays|visits|remembers|opens|blows|says"
PROPER = ("korea", "korean", "koreans", "mexico", "mexican", "china", "chinese", "sofia")


def ordinal_suffix(n: int) -> str:
    if 10 <= n % 100 <= 20:
        return "th"
    return {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")


def sentences(text: str):
    return [x.strip() for x in re.findall(r"[^.!?]+[.!?]?", text) if x.strip()]


# ---------------------------------------------------------------- tutor
def tutor_check(intro: str, body: str, concl: str):
    """Rule-based checks. Every '통과' appears only when no matching error was found."""
    full = " ".join(t.strip() for t in (intro, body, concl) if t.strip())
    if not full:
        return [("tip", "아직 작성된 문장이 없어요! 도입 칸에 <code>Dear Sofia, Hi! My birthday is on ...</code> 부터 적어볼까요?")]
    out, low = [], full.lower()
    code = lambda x: f"<code>{htmlmod.escape(x)}</code>"

    # 1. greeting
    out.append(("good", "<b>인사 통과!</b> Dear로 편지를 시작했어요.") if re.match(r"dear\b", low)
               else ("tip", f"<b>인사 제안:</b> 도입을 {code('Dear Sofia,')}로 시작해 보세요."))

    # 2. ordinal dates
    date_err = []
    for m in re.finditer(r"\b(\d{1,2})\s*(st|nd|rd|th)\b", low):
        n, suf = int(m.group(1)), m.group(2)
        if n < 1 or n > 31:
            date_err.append(f"{code(m.group(0))} → 날짜는 1~31 사이로 써요.")
        elif suf != ordinal_suffix(n):
            date_err.append(f"{code(m.group(0))} → {code(f'{n}{ordinal_suffix(n)}')}")
    for wrong, right in BAD_ORD_WORDS.items():
        if re.search(rf"\b{wrong}\b", low):
            date_err.append(f"{code(wrong)} → {code(right)}")
    for m in re.finditer(rf"\b(in|at)\s+({MONTHS})\s+(\d{{1,2}}|{ORD_WORDS})", full, re.I):
        date_err.append(f"{code(m.group(0))} → 날짜 앞에는 {code('on')}을 써요. ({code('on ' + m.group(2) + ' ...')})")
    for m in re.finditer(rf"\b({MONTHS})\b", full, re.I):
        if m.group(1)[0].islower():
            date_err.append(f"{code(m.group(1))} → 달 이름은 대문자로 시작해요. ({code(m.group(1).capitalize())})")
            break
    has_date = (re.search(rf"\b({MONTHS})\s+(the\s+)?(\d{{1,2}}\s*(st|nd|rd|th)|{ORD_WORDS})\b", full, re.I)
                or re.search(rf"\b(\d{{1,2}}\s*(st|nd|rd|th)|{ORD_WORDS})\s+of\s+({MONTHS})\b", full, re.I))
    bare = re.search(rf"\b({MONTHS})\s+(\d{{1,2}})(?!\s*(st|nd|rd|th))\b", full, re.I)
    if date_err:
        out.append(("tip", "<b>날짜 표현 확인:</b><br>" + "<br>".join(dict.fromkeys(date_err))))
    elif bare:
        out.append(("tip", f"<b>서수 빠짐:</b> {code(bare.group(0))} → 숫자 뒤에 st/nd/rd/th를 붙여요. "
                           f"({code(bare.group(0) + ordinal_suffix(int(bare.group(2))))})"))
    elif has_date:
        out.append(("good", "<b>서수 날짜 표현 통과!</b> 달 이름과 서수 날짜를 정확하게 썼어요."))
    else:
        out.append(("tip", f"<b>날짜 수정 제안:</b> 생일 날짜는 {code('July 15th')} 또는 {code('May 3rd')}처럼 <b>달 + 서수</b>로 적어주세요!"))

    # 3. because
    typo_bec = [w for w in TYPOS if TYPOS[w] == "because" and re.search(rf"\b{w}\b", low)]
    if re.search(r"\bbecause\b", low):
        out.append(("good", "<b>이유 설명(because) 통과!</b> 풍습의 이유를 잘 연결했어요."))
    elif typo_bec:
        out.append(("tip", f"<b>철자 확인:</b> {code(typo_bec[0])} → {code('because')}"))
    else:
        out.append(("tip", f"<b>이유 보완 제안:</b> 본론에 {code('because')}를 넣어 한국 생일 풍습의 이유를 설명해 보세요!"))

    # 4. Wh-questions
    q_err, q_ok = [], False
    for sent in sentences(full):
        sl = sent.lower()
        if not re.match(r"(when|what|why|where|who|how|which)\b", sl):
            continue
        if not sent.endswith("?"):
            q_err.append(f"{code(sent)} → 질문은 물음표(?)로 끝내요.")
        wo = re.match(rf"(when|what|why|where|how|which)(\s+(time|food|day|kind of \w+|\w+ food))?\s+({SUBJ})\s+(?!do\b|does\b|did\b|is\b|are\b|am\b|was\b|were\b|can\b|will\b)(\w+)", sl)
        if wo:
            q_err.append(f"{code(wo.group(0))} → 의문사 뒤에 do/does를 넣어요. (예: {code('What do you eat?')})")
        agr = re.search(r"\b(does)\s+(you|they|we|i|people)\b|\b(do)\s+(he|she|it|your (?:mom|mother|dad|father|sister|brother|family))\b", sl)
        if agr:
            g = agr.group(0)
            fix = ("do " if g.startswith("does") else "does ") + g.split(" ", 1)[1]
            q_err.append(f"{code(g)} → {code(fix)}")
        vs = re.search(rf"\b(do|does|did)\s+({SUBJ})\s+({S_VERBS})\b", sl)
        if vs:
            base = re.sub(r"(ies)$", "y", vs.group(3))
            base = {"has": "have", "does": "do", "goes": "go"}.get(vs.group(3), re.sub(r"s$", "", base))
            q_err.append(f"{code(vs.group(0))} → do/does 뒤에는 동사원형을 써요. ({code(base)})")
        if not q_err:
            q_ok = True
    if q_err:
        out.append(("tip", "<b>의문사 질문 확인:</b><br>" + "<br>".join(dict.fromkeys(q_err))))
    elif q_ok:
        out.append(("good", "<b>의문사 질문 통과!</b> Sofia에게 묻는 질문과 물음표(?)가 잘 쓰였어요."))
    else:
        out.append(("tip", f"<b>질문 추가 제안:</b> 마무리에 {code('What do you eat on your birthday?')} 처럼 의문사 질문을 넣어보세요!"))

    # 5. grammar in statements: subject-verb agreement
    sv = []
    for m in re.finditer(rf"(\w+\s+)?\b(i|we|they|you|people|koreans|mexicans|korean people|mexican people)\s+({S_VERBS})\b", low):
        if not (m.group(1) or "").strip() in ("do", "does", "did", "can", "will", "to"):
            sv.append(f"{code(m.group(0).strip())} → 주어가 {code(m.group(2))}이면 동사에 -s를 붙이지 않아요.")
    for m in re.finditer(rf"(\w+\s+)?\b(he|she|it|my mom|my mother|my dad|my father|my family|everyone)\s+({BASE_VERBS})\b", low):
        if not (m.group(1) or "").strip() in ("do", "does", "did", "can", "will", "to", "let", "make", "help"):
            sv.append(f"{code(m.group(0).strip())} → 주어가 {code(m.group(2))}이면 동사에 -s를 붙여요.")
    if sv:
        out.append(("tip", "<b>주어-동사 확인:</b><br>" + "<br>".join(dict.fromkeys(sv))))

    # 6. capitals
    cap = []
    if re.search(r"(^|[\s,])i([\s',.!?]|$)", full):
        cap.append(f"나를 뜻하는 {code('I')}는 항상 대문자로 써요.")
    starts = [x for x in sentences(full) if x[0].islower()]
    if starts:
        cap.append(f"{code(starts[0][:30])} → 문장 첫 글자는 대문자로 써요.")
    names = sorted({m.group(0) for m in re.finditer(r"\b(" + "|".join(PROPER) + r")\b", full)})
    if names:
        cap.append(f"{code(names[0])} → 나라·사람 이름은 대문자로 시작해요. ({code(names[0].capitalize())})")
    if cap:
        out.append(("tip", "<b>대문자 확인:</b><br>" + "<br>".join(cap)))

    # 7. spelling
    typos = [w for w in TYPOS if TYPOS[w] != "because" and re.search(rf"\b{w.strip()}\b", low)]
    if typos:
        out.append(("tip", "<b>철자 확인:</b> " + ", ".join(f"{code(w.strip())} → {code(TYPOS[w].strip())}" for w in typos)))

    # 8. closing (looked for in the conclusion only)
    end = (concl or full).lower()
    out.append(("good", "<b>끝인사 통과!</b>") if re.search(r"(your friend|best wishes|take care|sincerely|love,|from,?\s+\w+\s*$)", end)
               else ("tip", f"<b>끝인사 제안:</b> 마지막에 {code('Your friend, 이름')}을 써 보세요."))
    return out


FONT_CSS = ("<link href='https://fonts.googleapis.com/css2?family=Gaegu&family=Nanum+Pen+Script&family=Gowun+Dodum"
            "&family=Gowun+Batang&display=swap' rel='stylesheet'>")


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
        bubbles = ss.get("tutor_bubbles") or [("tip", f"<b>{t}:</b><br>{x}") for t, x in data.TUTOR_TIPS]
        ui.html('<div class="bp-label">AXO의 글쓰기 튜터</div>')
        ui.html("".join(f'<div class="bp-bubble {k}">{m}</div>' for k, m in bubbles))
        c1, c2 = st.columns([1.4, 1])
        if c1.button("내 글 검사받기", type="primary", icon=":material/spellcheck:", width="stretch"):
            ss.tutor_bubbles = tutor_check(ss.get("w_intro", ""), ss.get("w_body", ""), ss.get("w_conclusion", ""))
            n_tip = sum(k == "tip" for k, _ in ss.tutor_bubbles)
            ui.react("correct", "완벽해! 이대로 올려도 돼.") if n_tip == 0 else \
                ui.react("hint", f"고칠 곳이 {n_tip}개 있어. 같이 고쳐 보자!")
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
