"""Shared design and helpers for every page.

Style: calm and minimal. Light gray page, white cards, one magenta accent,
thin line icons, Apple-like segmented tabs. Birthday touches stay small:
party-item stickers, a cake mark, post-it tips.

Each page starts with:
    import ui
    ui.setup("reading")
"""

import json
import random

import streamlit as st

INK, INK_2, LINE, BG = "#1C1C1E", "#6E6E73", "#E3E3E8", "#F4F4F6"
MAG, MAG_DARK, MAG_SOFT = "#C0157A", "#9A0F61", "#FBE8F2"

# ---------------------------------------------------------------- missions
MISSIONS = [
    # key, menu label, page file, icon, party item earned
    ("intro", "Introduction", "pages/1_Introduction.py", "spark", None),
    ("reading", "Reading", "pages/2_Reading.py", "book", None),
    ("quiz", "Reading Quiz", "pages/3_Reading_Quiz.py", "question", "candle"),
    ("vocab", "Vocabulary", "pages/4_Vocabulary.py", "cards", "balloon"),
    ("wh", "Wh-questions", "pages/5_Wh_Questions.py", "question", None),
    ("ordinal", "Ordinal numbers", "pages/6_Ordinal_Numbers.py", "calendar", "cake"),
    ("writing", "Writing", "pages/7_Writing.py", "pen", "gift"),
    ("review", "Wrap-up", "pages/8_Wrap_up.py", "board", None),
]
MISSION = {m[0]: m for m in MISSIONS}
PARTY_ITEMS = [("candle", "Candles"), ("balloon", "Balloons"), ("cake", "Cake"), ("gift", "Gifts")]

# ---------------------------------------------------------------- icons
_ICONS = {
    "cake": '<path d="M4 21h16"/><path d="M5 21v-7a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v7"/>'
            '<path d="M5 16c1.5 1 3 1 4.5 0s3-1 4.5 0 3 1 4.5 0"/><path d="M12 12V8"/>'
            '<path d="M12 4.5c.8.9.8 1.8 0 2.5-.8-.7-.8-1.6 0-2.5z"/>',
    "candle": '<rect x="9" y="10" width="6" height="11" rx="1.5"/><path d="M12 10V8"/>'
              '<path d="M12 3c1.2 1.3 1.2 2.6 0 3.6-1.2-1-1.2-2.3 0-3.6z"/>',
    "balloon": '<path d="M12 3a6 6 0 0 0-6 6c0 3.6 3 7 6 7s6-3.4 6-7a6 6 0 0 0-6-6z"/>'
               '<path d="m11 16-1 2h4l-1-2"/><path d="M12 18c0 1.5-2 2-1 3.5"/>',
    "gift": '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M5 12v9h14v-9"/><path d="M12 8v13"/>'
            '<path d="M12 8C10 4 6.5 4.5 7 7c.3 1 2 1 5 1zM12 8c2-4 5.5-3.5 5-1-.3 1-2 1-5 1z"/>',
    "spark": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/>',
    "book": '<path d="M4 5a2 2 0 0 1 2-2h5v17H6a2 2 0 0 0-2 2z"/><path d="M20 5a2 2 0 0 0-2-2h-5v17h5a2 2 0 0 1 2 2z"/>',
    "cards": '<rect x="7" y="3" width="13" height="15" rx="2"/><path d="M4 7v12a2 2 0 0 0 2 2h10"/>',
    "question": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.5 2.3c-.6.3-1 .9-1 1.6v.6"/><path d="M12 17h.01"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M8 15h3"/>',
    "pen": '<path d="M4 20h4L19 9a2.8 2.8 0 0 0-4-4L4 16z"/><path d="m14 6 4 4"/>',
    "board": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20l2-4M16 20l-2-4"/><path d="M7 9h6M7 12h9"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "people": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/>'
              '<path d="M16 4.5a3 3 0 0 1 0 6"/><path d="M18 14.5c1.8.8 3 2.7 3 5"/>',
}


def icon_svg(name: str, size: int = 22) -> str:
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{_ICONS[name]}</svg>')


def html(markup: str) -> None:
    st.markdown(markup, unsafe_allow_html=True)


def embed(doc: str, height: int) -> None:
    """Show a small HTML/JS page in an iframe. Uses st.iframe (new Streamlit) and falls back to
    components.html on older versions, so the app keeps working across Streamlit updates."""
    if hasattr(st, "iframe"):
        st.iframe(doc, height=max(height, 1))
    else:
        import streamlit.components.v1 as components  # older Streamlit only
        components.html(doc, height=height)


# ---------------------------------------------------------------- css
_CSS = """
<style>
:root{--ink:INK;--ink2:INK_2;--line:LINE;--bg:BG;--mag:MAG;--magd:MAG_DARK;--mags:MAG_SOFT;
 --font:-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Roboto,"Apple SD Gothic Neo","Malgun Gothic","Helvetica Neue",Arial,sans-serif;}
html,body,.stApp,.stMarkdown,button,input,textarea,select{font-family:var(--font);}
.stApp{background:var(--bg);}
[data-testid="stHeader"]{background:transparent;}
.block-container,[data-testid="stMainBlockContainer"]{max-width:980px;padding-top:2.6rem;}
[data-testid="stSidebar"]{background:#FAFAFB;border-right:1px solid var(--line);}
h1,h2,h3{color:var(--ink);letter-spacing:-.02em;}

/* cards: containers with key="card_..." */
[class*="st-key-card"]{background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px 22px;
 box-shadow:0 1px 2px rgba(0,0,0,.04);}

/* buttons */
.stButton>button,[data-testid="stFormSubmitButton"]>button{border-radius:12px;min-height:42px;font-weight:600;}
.stButton>button[kind="secondary"]:hover{border-color:var(--mag);color:var(--mag);}
.stButton>button[kind="primary"]:hover,[data-testid="stFormSubmitButton"]>button[kind="primary"]:hover{background:var(--magd);border-color:var(--magd);}
[data-baseweb="input"],[data-baseweb="select"]>div,[data-baseweb="textarea"]{border-radius:12px;}

/* Apple-style segmented tabs */
[data-testid="stTabs"] [role="tablist"],[data-baseweb="tab-list"]{background:#E8E8ED;border-radius:999px;padding:4px;gap:4px;width:fit-content;border:none;margin-bottom:12px;}
[data-testid="stTab"],[data-baseweb="tab"]{border-radius:999px;padding:7px 16px!important;height:auto;font-weight:600;border:none!important;color:var(--ink2);}
[data-testid="stTab"]::after,[data-testid="stTab"]::before{display:none!important;}
[data-testid="stTab"][aria-selected="true"],[data-baseweb="tab"][aria-selected="true"]{background:#fff;color:var(--ink);box-shadow:0 1px 4px rgba(0,0,0,.10);}
[data-testid="stTab"] p,[data-testid="stTab"] span{color:inherit!important;}
[data-baseweb="tab-highlight"],[data-baseweb="tab-border"],[data-testid="stTabs"] .react-aria-SelectionIndicator{display:none!important;}

/* page title */
.bp-title{display:flex;gap:14px;align-items:center;margin:0 0 18px;}
.bp-tile{width:46px;height:46px;border-radius:14px;flex:none;display:flex;align-items:center;justify-content:center;background:var(--mags);color:var(--mag);}
.bp-title h1{margin:0;padding:0;font-size:1.9rem;font-weight:700;line-height:1.1;}
.bp-title p{margin:2px 0 0;color:var(--ink2);font-size:.92rem;}
.bp-label{font-size:.8rem;font-weight:600;color:var(--ink2);margin:0 0 6px;}
.bp-badge{display:inline-block;font-size:.72rem;font-weight:700;padding:2px 9px;border-radius:999px;background:#EDEDF1;color:var(--ink2);margin-right:6px;}
.bp-badge.hard{background:var(--mags);color:var(--mag);}

/* reading */
.bp-passage{font-size:1.08rem;line-height:1.95;color:var(--ink);}
.bp-word{border-bottom:2px dotted var(--mag);font-weight:600;}
.bp-ev{background:var(--mags);border-radius:4px;padding:1px 2px;}
.bp-bubble{background:#F6F6F8;border:1px solid var(--line);border-radius:14px 14px 14px 4px;padding:10px 12px;margin:0 0 8px;font-size:.92rem;line-height:1.5;}
.bp-bubble.good{background:#EEF7F0;border-color:#CFE6D5;}
.bp-bubble.tip{background:#FFF4FA;border-color:#F3C9DF;}
.bp-bubble code{background:rgba(0,0,0,.05);padding:1px 4px;border-radius:4px;font-size:.85rem;}
.bp-ko{color:var(--ink2);line-height:1.8;}

/* sidebar progress */
.bp-side h4{font-size:.78rem;color:var(--ink2);margin:6px 0 8px;font-weight:600;}
.bp-items{display:flex;gap:8px;margin-bottom:6px;}
.bp-item{width:40px;height:40px;border-radius:12px;display:flex;align-items:center;justify-content:center;border:1px dashed #C7C7CC;color:#C7C7CC;}
.bp-item.on{border:1px solid var(--mag);background:var(--mags);color:var(--mag);}
.bp-mlist{list-style:none;padding:0;margin:0;}
.bp-mlist li{display:flex;align-items:center;gap:8px;font-size:.88rem;color:var(--ink2);padding:3px 0;}
.bp-mlist li .d{width:16px;height:16px;border-radius:50%;border:1.5px solid #C7C7CC;display:flex;align-items:center;justify-content:center;flex:none;}
.bp-mlist li.on{color:var(--ink);}
.bp-mlist li.on .d{background:var(--mag);border-color:var(--mag);color:#fff;}

/* post-it tips */
[class*="st-key-postit"]{background:#FFF4FA;border:1px solid #F3C9DF;border-radius:6px;padding:12px 14px 8px;
 transform:rotate(-1deg);box-shadow:0 6px 14px rgba(28,28,30,.08);max-width:380px;position:relative;margin:4px 0 10px;}
[class*="st-key-postit"]::before{content:"";position:absolute;top:-9px;left:50%;width:64px;height:16px;margin-left:-32px;
 background:rgba(200,200,206,.55);border-radius:2px;transform:rotate(2deg);}
.pi-t{font-size:1rem;font-weight:600;color:var(--ink);line-height:1.45;}
.pi-k{font-size:.9rem;color:var(--ink2);margin-top:3px;line-height:1.45;}
[class*="st-key-postit"] .stButton>button{min-height:30px;padding:2px 12px;font-size:.85rem;background:transparent;border:none;color:var(--mag);}

/* landing */
.bp-hero h1{font-size:2.5rem;line-height:1.08;font-weight:700;margin:6px 0 10px;padding:0;}
.bp-hero h1 em{font-style:normal;color:var(--mag);}
.bp-hero p{color:var(--ink2);font-size:1.02rem;max-width:36ch;}
.bp-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;}
.bp-chip{display:flex;align-items:center;gap:6px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 12px;font-size:.88rem;font-weight:600;color:var(--ink);}
.bp-chip span{color:var(--mag);display:flex;}
</style>
"""
for _k, _v in {"INK_2": INK_2, "INK": INK, "LINE": LINE, "BG": BG, "MAG_DARK": MAG_DARK,
               "MAG_SOFT": MAG_SOFT, "MAG": MAG}.items():
    _CSS = _CSS.replace(_k, _v)


def apply() -> None:
    st.session_state.pop("_side_box", None)  # a sidebar slot belongs to one run of one page only
    html(_CSS)


# ---------------------------------------------------------------- state
def init_state() -> None:
    ss = st.session_state
    ss.setdefault("user", None)
    ss.setdefault("nickname", None)
    ss.setdefault("is_admin", False)
    ss.setdefault("done", set())        # finished mission keys
    ss.setdefault("qs", {})             # question states
    ss.setdefault("tips_on", False)     # post-it tips (first login)
    ss.setdefault("tips_seen", set())
    ss.setdefault("sound", True)


def complete(key: str) -> None:
    """Mark a mission as finished (gives its party item)."""
    if key not in st.session_state.done:
        st.session_state.done.add(key)
        item = MISSION[key][4]
        if item:
            st.toast(f"New party item: {dict(PARTY_ITEMS)[item]}", icon=":material/celebration:")
        fanfare(big=True)


def items_earned() -> set:
    return {MISSION[k][4] for k in st.session_state.done if k in MISSION and MISSION[k][4]}


def log_out():
    for k in ("user", "nickname"):
        st.session_state[k] = None
    st.session_state.is_admin = False


# ---------------------------------------------------------------- layout
def page_title(icon: str, title: str, subtitle: str = "") -> None:
    sub = f"<p>{subtitle}</p>" if subtitle else ""
    html(f'<div class="bp-title"><div class="bp-tile">{icon_svg(icon, 24)}</div><div><h1>{title}</h1>{sub}</div></div>')


def _tips_on():
    st.session_state.tips_on = True
    st.session_state.tips_seen = set()


def _tips_off():
    st.session_state.tips_on = False


# ---------------------------------------------------------------- debug mode
def debug_allowed() -> bool:
    """Admin always; students only when `debug = true` is set in Streamlit Secrets."""
    try:
        flag = bool(st.secrets.get("debug", False))
    except Exception:
        flag = False
    return st.session_state.get("is_admin") or flag


def is_debug() -> bool:
    return bool(st.session_state.get("debug")) and debug_allowed()


def all_qids() -> list:
    import data
    ids = ["intro_kw", "vocab_match"] + [q["id"] for q in data.READING_QUIZ + data.CONTEXT_QUIZ + data.CAKE_QUIZ]
    ids += [q["id"] for q in data.WH_CHOOSE + data.WH_ORDER + data.WH_ERRORS]
    ids += [f"ordinal_t{i}" for i in range(3)] + [f"review_{n}" for n in data.CHALK]
    return ids


def debug_solve_all():
    for q in all_qids():
        st.session_state.qs[q] = {"att": 0, "done": True, "first": True, "correct": True}


def debug_complete_all():
    debug_solve_all()
    st.session_state.done = {m[0] for m in MISSIONS}


def debug_reset():
    ss = st.session_state
    ss.qs, ss.done = {}, set()
    for k in [k for k in ss.keys() if str(k).startswith(("r_", "t_", "ord_", "att_", "mt_", "ty_", "_shuffles", "chalk_"))]:
        del ss[k]


def sidebar() -> None:
    ss = st.session_state
    with st.session_state.get("_side_box") or st.sidebar:
        postit("sidebar", "Your missions and party items live here. Go from top to bottom.",
               "미션 목록과 모은 파티 아이템이 여기 보여요. 위에서부터 차례로 진행해요.")
        got = items_earned()
        items = "".join(f'<div class="bp-item{" on" if k in got else ""}" title="{label}">{icon_svg(k, 20)}</div>'
                        for k, label in PARTY_ITEMS)
        rows = "".join(
            f'<li class="{"on" if k in ss.done else ""}"><span class="d">{icon_svg("check", 11) if k in ss.done else ""}</span>{label}</li>'
            for k, label, *_ in MISSIONS)
        html(f'<div class="bp-side"><h4>Party items · {len(got)}/4</h4><div class="bp-items">{items}</div>'
             f'<h4>Missions · {len(ss.done)}/{len(MISSIONS)}</h4><ul class="bp-mlist">{rows}</ul></div>')
        st.write("")
        if ss.tips_on:
            st.button("Hide tips", icon=":material/visibility_off:", on_click=_tips_off)
        else:
            st.button("Show tips", icon=":material/sticky_note_2:", on_click=_tips_on)
        # widget state is reset when the page changes, so each toggle copies its value into plain state
        st.toggle("Sound effects", value=ss.get("sound", True), key="_w_sound",
                  on_change=lambda: ss.update(sound=ss._w_sound))
        if debug_allowed():
            st.toggle("Debug mode", value=ss.get("debug", False), key="_w_debug",
                      on_change=lambda: ss.update(debug=ss._w_debug),
                      help="For teachers and testing: skip ahead and preview results.")
            if ss.get("debug"):
                with st.expander("Debug tools", expanded=True, icon=":material/build:"):
                    st.button("Solve all questions", on_click=debug_solve_all, width="stretch")
                    st.button("Complete all missions", on_click=debug_complete_all, width="stretch")
                    st.button("Reset my progress", on_click=debug_reset, width="stretch")
        st.button("Log out", icon=":material/logout:", on_click=log_out)


def setup(key: str, subtitle: str = "") -> None:
    """Page config, style, login check, sidebar and title for a mission page."""
    _, label, _, icon, _ = MISSION[key]
    st.set_page_config(page_title=f"{label} · Birthday Party Mission", page_icon=":material/cake:", layout="wide")
    apply()
    init_state()
    if not st.session_state.user:
        page_title("cake", "Please log in first", "로그인 후 이용할 수 있어요.")
        st.page_link("Home.py", label="Go to Log in", icon=":material/login:")
        st.stop()
    st.session_state["_side_box"] = st.sidebar.container()   # filled by finish() at the end of the page
    n = [m[0] for m in MISSIONS].index(key) + 1
    page_title(icon, label, subtitle or f"Mission {n} of {len(MISSIONS)}")
    if is_debug():
        st.caption(":material/build: Debug mode is on")


def next_button(key: str) -> None:
    """Link to the next mission at the bottom of a page."""
    keys = [m[0] for m in MISSIONS]
    i = keys.index(key)
    if i + 1 < len(MISSIONS):
        nxt = MISSIONS[i + 1]
        st.page_link(nxt[2], label=f"Next: {nxt[1]}", icon=":material/arrow_forward:")


# ---------------------------------------------------------------- post-it tips
def postit(key: str, text: str, ko: str = "") -> None:
    ss = st.session_state
    if not ss.get("tips_on") or key in ss.get("tips_seen", set()):
        return
    with st.container(key=f"postit_{key}"):
        html(f'<div class="pi-t">{text}</div>' + (f'<div class="pi-k">{ko}</div>' if ko else ""))
        if st.button("Got it", key=f"pi_{key}", icon=":material/check:"):
            ss.tips_seen.add(key)
            st.rerun()


# ---------------------------------------------------------------- questions with hints
def ask(qid: str, prompt: str, options: list, answer: str, hint: str, explain: str,
        badge: str = "", horizontal: bool = False, on_reveal=None) -> bool:
    """Multiple choice with the common rule: 1st wrong -> hint, 2nd wrong -> answer + explanation.
    Returns True once the question is finished."""
    qs = st.session_state.qs
    q = qs.setdefault(qid, {"att": 0, "done": False, "first": False, "correct": False})
    with st.container(key=f"card_q_{qid}"):
        if badge:
            html(f'<span class="bp-badge{" hard" if badge == "Hard" else ""}">{badge}</span>')
        st.markdown(f"**{prompt}**")
        choice = st.radio(prompt, options, index=None, key=f"r_{qid}", disabled=q["done"],
                          label_visibility="collapsed", horizontal=horizontal)
        if not q["done"]:
            if st.button("Check", key=f"b_{qid}", type="primary"):
                if choice is None:
                    st.warning("Choose an answer first.", icon=":material/touch_app:")
                elif choice == answer:
                    q.update(done=True, correct=True, first=(q["att"] == 0))
                    st.session_state["_cheer"] = True
                    st.rerun()
                else:
                    q["att"] += 1
                    if q["att"] >= 2:
                        q.update(done=True)
                    st.rerun()
            if q["att"] == 1:
                st.info(f"Hint: {hint}", icon=":material/lightbulb:")
        else:
            if q["correct"]:
                st.success(f"Correct! {explain}", icon=":material/check_circle:")
            else:
                st.error(f"The answer is **{answer}**. {explain}", icon=":material/info:")
            if on_reveal:
                on_reveal()
    return q["done"]


def record(qid: str, correct: bool, first: bool) -> None:
    """Save a result from a custom activity (typing, ordering...) in the same format as ask()."""
    st.session_state.qs[qid] = {"att": 0 if first else 1, "done": True, "first": first, "correct": correct}


def all_done(qids) -> bool:
    qs = st.session_state.qs
    return all(qs.get(q, {}).get("done") for q in qids)


def accuracy(prefix: str):
    """(first-try correct, total finished) for questions whose id starts with prefix."""
    qs = [v for k, v in st.session_state.qs.items() if k.startswith(prefix) and v.get("done")]
    return sum(v["first"] for v in qs), len(qs)


# ---------------------------------------------------------------- sound + confetti
def fanfare(big: bool = False) -> None:
    """Short celebration sound (and confetti for big moments). Respects the sidebar sound switch."""
    sound = st.session_state.get("sound", True)
    notes = "[[523.25,0,.14],[659.25,.15,.14],[783.99,.3,.14],[1046.5,.45,.28]]" if big else "[[659.25,0,.1],[987.77,.1,.18]]"
    confetti = """
const c=document.createElement('canvas');c.width=innerWidth;c.height=120;document.body.appendChild(c);
const x=c.getContext('2d'),cols=['#C0157A','#E86BAE','#FBE8F2','#8E8E93','#D1D1D6'];
const P=Array.from({length:70},()=>({x:Math.random()*c.width,y:-Math.random()*120,w:4+Math.random()*6,h:3+Math.random()*4,
 v:1.5+Math.random()*2.5,r:Math.random()*6,c:cols[Math.floor(Math.random()*cols.length)]}));
let f=0;(function a(){x.clearRect(0,0,c.width,c.height);P.forEach(p=>{p.y+=p.v;p.r+=.1;x.save();x.translate(p.x,p.y);x.rotate(p.r);
x.fillStyle=p.c;x.fillRect(-p.w/2,-p.h/2,p.w,p.h);x.restore()});if(++f<90)requestAnimationFrame(a);else x.clearRect(0,0,c.width,c.height)})();""" if big else ""
    play = f"""try{{const A=new (window.AudioContext||window.webkitAudioContext)();{notes}.forEach(([fq,t,d])=>{{
const o=A.createOscillator(),g=A.createGain();o.type='triangle';o.frequency.value=fq;g.gain.setValueAtTime(.18,A.currentTime+t);
g.gain.exponentialRampToValueAtTime(.001,A.currentTime+t+d);o.connect(g);g.connect(A.destination);o.start(A.currentTime+t);o.stop(A.currentTime+t+d)}})}}catch(e){{}}""" if sound else ""
    if big:
        st.balloons()
    if play:
        embed(f"<html><body style='margin:0'><script>{play}</script></body></html>", 0)


# ---------------------------------------------------------------- typed answers with hints
def ask_text(qid: str, prompt_html: str, answers: list, hint: str, explain: str = "", placeholder: str = "Type your answer") -> bool:
    """Typed answer with the common rule: 1st wrong -> hint, 2nd wrong -> answer."""
    qs = st.session_state.qs
    q = qs.setdefault(qid, {"att": 0, "done": False, "first": False, "correct": False})
    norm = lambda t: " ".join(t.lower().replace(".", "").replace(",", "").split())
    with st.container(key=f"card_q_{qid}"):
        html(prompt_html)
        typed = st.text_input(qid, key=f"t_{qid}", placeholder=placeholder, disabled=q["done"], label_visibility="collapsed")
        if not q["done"]:
            if st.button("Check", key=f"b_{qid}", type="primary"):
                if not typed.strip():
                    st.warning("Type an answer first.", icon=":material/keyboard:")
                elif norm(typed) in [norm(a) for a in answers]:
                    q.update(done=True, correct=True, first=(q["att"] == 0))
                    st.session_state["_cheer"] = True
                    st.rerun()
                else:
                    q["att"] += 1
                    if q["att"] >= 2:
                        q.update(done=True)
                    st.rerun()
            if q["att"] == 1:
                st.info(f"Hint: {hint}", icon=":material/lightbulb:")
        elif q["correct"]:
            st.success(f"Correct! {explain}", icon=":material/check_circle:")
        else:
            st.error(f"The answer is **{answers[0]}**. {explain}", icon=":material/info:")
    return q["done"]


def cheer_if_needed() -> None:
    """Play the small sound once after a correct answer (call near the end of a page)."""
    if st.session_state.pop("_cheer", False):
        fanfare()


def finish(key: str = "") -> None:
    """End of every mission page: sound, up-to-date sidebar, link to the next mission."""
    cheer_if_needed()
    sidebar()
    if key:
        st.write("")
        next_button(key)


# ---------------------------------------------------------------- speech (runs in the browser)
_PLAY = '<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M7 4.5v15l13-7.5z"/></svg>'
_STOP = '<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="6" width="12" height="12" rx="2"/></svg>'


def speak(text: str, label: str = "Listen", rate_control: bool = False) -> None:
    """A small play button that reads English text aloud (browser speech, optional speed)."""
    t = json.dumps(text)
    rate = ('<select id="r" aria-label="speed"><option value="0.7">0.7x</option><option value="0.9" selected>0.9x</option>'
            '<option value="1">1.0x</option><option value="1.2">1.2x</option></select>'
            f'<button id="s" aria-label="stop">{_STOP}Stop</button>') if rate_control else ""
    embed(f"""
<html><body style="margin:0;background:transparent;font-family:-apple-system,Segoe UI,Roboto,sans-serif">
<style>
button,select{{font:600 13px/1 -apple-system,Segoe UI,Roboto,sans-serif;height:32px;border-radius:10px;border:1px solid #D1D1D6;
 background:#fff;color:#1C1C1E;padding:0 12px;display:inline-flex;align-items:center;gap:6px;cursor:pointer;margin-right:6px}}
button:hover{{border-color:{MAG};color:{MAG}}} #p{{background:{MAG};border-color:{MAG};color:#fff}}
</style>
<button id="p">{_PLAY}{label}</button>{rate}
<script>
const say=()=>{{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance({t});u.lang='en-US';
 const r=document.getElementById('r');u.rate=r?parseFloat(r.value):0.9;
 const v=speechSynthesis.getVoices().find(v=>/en[-_]US/i.test(v.lang));if(v)u.voice=v;speechSynthesis.speak(u);}};
document.getElementById('p').onclick=say;
const s=document.getElementById('s');if(s)s.onclick=()=>speechSynthesis.cancel();
</script></body></html>""", 40)


def shuffled(seq, seed_key: str):
    """Shuffle once per session (stable across reruns)."""
    store = st.session_state.setdefault("_shuffles", {})
    if seed_key not in store:
        items = list(seq)
        random.shuffle(items)
        store[seed_key] = items
    return store[seed_key]
