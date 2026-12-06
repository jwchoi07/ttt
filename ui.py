"""Shared design and helpers for every page.

Style: Duolingo-like. Rounded cards and chunky "press-down" buttons, magenta accent,
Axo the axolotl mascot (axo.py), sticker-style party items and handwritten post-it tips.

Each page starts with:
    import ui
    ui.setup("reading")
"""

import json
import random

import html as _h
import re

import streamlit as st

import axo

INK, INK_2, LINE, BG = "#2B2230", "#7A6B75", "#F0DCE6", "#FFF8FB"
MAG, MAG_DARK, MAG_SOFT = "#C0157A", "#8E0F5A", "#FFE4F0"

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
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@600;700;800;900&family=Gaegu:wght@400;700&family=Patrick+Hand&display=swap');
:root{--ink:INK;--ink2:INK_2;--line:LINE;--bg:BG;--mag:MAG;--magd:MAG_DARK;--mags:MAG_SOFT;
 --font:"Nunito","Apple SD Gothic Neo","Malgun Gothic","Segoe UI",Roboto,sans-serif;
 --hand:"Gaegu","Patrick Hand",cursive;--hand-en:"Patrick Hand","Gaegu",cursive;}
html,body,.stApp,.stMarkdown,button,input,textarea,select,label,p{font-family:var(--font);}
.stApp{background:var(--bg);color:var(--ink);}
.stMarkdown p,.stMarkdown li{font-weight:600;}
[data-testid="stHeader"]{background:transparent;}
.block-container,[data-testid="stMainBlockContainer"]{max-width:1000px;padding-top:2.6rem;}
[data-testid="stSidebar"]{background:#fff;border-right:2px solid var(--line);}
h1,h2,h3{color:var(--ink);font-weight:900!important;letter-spacing:-.01em;}

/* cards: containers with key="card_..." */
[class*="st-key-card"]{background:#fff;border:2px solid var(--line);border-radius:22px;padding:20px 22px;
 box-shadow:0 5px 0 var(--line);}

/* chunky press-down buttons */
.stButton>button,[data-testid="stFormSubmitButton"]>button,[data-testid="stDownloadButton"]>button{
 border-radius:16px;min-height:44px;font-weight:800;border:2px solid var(--line);background:#fff;color:var(--ink);
 box-shadow:0 4px 0 var(--line);transition:transform .06s,box-shadow .06s;}
.stButton>button:hover,[data-testid="stFormSubmitButton"]>button:hover{border-color:#E7BCD2;color:var(--mag);background:#fff;}
.stButton>button:active,[data-testid="stFormSubmitButton"]>button:active{transform:translateY(3px);box-shadow:0 1px 0 var(--line);}
.stButton>button[kind="primary"],[data-testid^="stBaseButton-primary"]{background:var(--mag)!important;border-color:var(--mag)!important;
 color:#fff!important;box-shadow:0 4px 0 var(--magd)!important;}
.stButton>button[kind="primary"]:hover,[data-testid^="stBaseButton-primary"]:hover{background:#D01C88!important;}
.stButton>button[kind="primary"]:active,[data-testid^="stBaseButton-primary"]:active{box-shadow:0 1px 0 var(--magd)!important;}
.stButton>button:disabled{box-shadow:0 4px 0 #EEE6EA!important;opacity:.55;}
[data-testid="stPageLink"] a{background:#fff;border:2px solid var(--line);border-radius:16px;box-shadow:0 4px 0 var(--line);padding:8px 16px;width:fit-content;}
[data-testid="stPageLink"] a p{font-weight:800;}
[data-testid="stPageLink"] a:hover{border-color:#E7BCD2;}

/* inputs, choices, alerts */
[data-baseweb="input"],[data-baseweb="select"]>div,[data-baseweb="textarea"]{border-radius:14px!important;border-width:2px!important;}
[data-testid="stRadioOption"]{background:#fff;border:2px solid var(--line);border-radius:14px;padding:8px 14px;
 margin:0 8px 8px 0;box-shadow:0 3px 0 var(--line);font-weight:700;}
[data-testid="stRadioOption"]:has(input:checked){border-color:var(--mag);background:var(--mags);box-shadow:0 3px 0 #E7A6C7;}
[data-testid="stAlertContainer"]{border-radius:16px;border:2px solid rgba(0,0,0,.05);}
[data-testid="stMetric"]{background:#fff;border:2px solid var(--line);border-radius:18px;padding:12px 16px;box-shadow:0 4px 0 var(--line);}
[data-testid="stExpander"] details{border:2px solid var(--line);border-radius:16px;}

/* pill tabs */
[data-testid="stTabs"] [role="tablist"],[data-baseweb="tab-list"]{background:#FBEAF2;border-radius:999px;padding:5px;gap:4px;width:fit-content;border:none;margin-bottom:12px;}
[data-testid="stTab"],[data-baseweb="tab"]{border-radius:999px;padding:7px 18px!important;height:auto;font-weight:800;border:none!important;color:var(--ink2);}
[data-testid="stTab"]::after,[data-testid="stTab"]::before{display:none!important;}
[data-testid="stTab"][aria-selected="true"],[data-baseweb="tab"][aria-selected="true"]{background:#fff;color:var(--mag);box-shadow:0 3px 0 #EBC3D6;}
[data-testid="stTab"] p,[data-testid="stTab"] span{color:inherit!important;font-weight:800;}
[data-baseweb="tab-highlight"],[data-baseweb="tab-border"],[data-testid="stTabs"] .react-aria-SelectionIndicator{display:none!important;}

/* page title */
.bp-title{display:flex;gap:14px;align-items:center;margin:0 0 20px;}
.bp-tile{width:48px;height:48px;border-radius:16px;flex:none;display:flex;align-items:center;justify-content:center;
 background:var(--mag);color:#fff;box-shadow:0 4px 0 var(--magd);}
.bp-title h1{margin:0;padding:0;font-size:2rem;font-weight:900;line-height:1.1;}
.bp-title p{margin:3px 0 0;color:var(--ink2);font-size:.92rem;font-weight:700;}
.bp-label{font-size:.78rem;font-weight:900;color:var(--mag);margin:0 0 8px;letter-spacing:.06em;}
.bp-badge{display:inline-block;font-size:.74rem;font-weight:800;padding:3px 10px;border-radius:999px;background:#F4ECF0;color:var(--ink2);margin-right:6px;}
.bp-badge.hard{background:var(--mags);color:var(--mag);}

/* reading */
.bp-passage{font-size:1.08rem;line-height:1.95;color:var(--ink);}
.bp-word{border-bottom:2px dotted var(--mag);font-weight:700;}
.bp-ev{background:#FFF1A8;border-radius:6px;padding:1px 3px;}
.bp-bubble{background:#FFF8FB;border:2px solid var(--line);border-radius:18px 18px 18px 6px;padding:10px 14px;margin:0 0 8px;font-size:.92rem;line-height:1.55;font-weight:600;}
.bp-bubble.good{background:#EAF8EF;border-color:#BFE8CC;}
.bp-bubble.tip{background:#FFF4E8;border-color:#FFD3A8;}
.bp-bubble code{background:rgba(255,255,255,.8);color:var(--magd);padding:1px 5px;border-radius:6px;font-size:.85rem;}
.bp-ko{color:var(--ink2);line-height:1.8;}

/* sidebar: sticker items + mission path */
.bp-side h4{font-size:.78rem;color:var(--mag);margin:8px 0 10px;font-weight:900;letter-spacing:.05em;}
.bp-items{display:flex;gap:10px;margin-bottom:8px;}
.bp-item{width:46px;height:46px;border-radius:15px;display:flex;align-items:center;justify-content:center;background:#fff;
 box-shadow:0 0 0 2px #F3E3EC,0 4px 8px rgba(120,60,90,.16);}
.bp-item:nth-child(1){transform:rotate(-6deg)}.bp-item:nth-child(2){transform:rotate(4deg)}
.bp-item:nth-child(3){transform:rotate(-3deg)}.bp-item:nth-child(4){transform:rotate(6deg)}
.bp-item.off{filter:grayscale(1);opacity:.35;box-shadow:0 0 0 2px #EEE;}
.bp-mlist{list-style:none;padding:0;margin:0;}
.bp-mlist li{display:flex;align-items:center;gap:10px;font-size:.9rem;font-weight:700;color:var(--ink2);padding:4px 0;}
.bp-mlist li .d{width:22px;height:22px;border-radius:8px;background:#F4ECF0;display:flex;align-items:center;justify-content:center;flex:none;font-size:.7rem;font-weight:900;}
.bp-mlist li.on{color:var(--ink);}
.bp-mlist li.on .d{background:var(--mag);color:#fff;box-shadow:0 2px 0 var(--magd);}
.bp-mlist li .clr{margin-left:auto;font-family:var(--hand-en);font-size:.95rem;color:var(--mag);transform:rotate(-6deg);}

/* sticker word + stamp */
.bp-stk{display:inline-block;font-family:var(--hand-en);font-size:1.45rem;line-height:1;padding:6px 14px;border-radius:14px;color:#fff;
 box-shadow:0 0 0 3px #fff,0 4px 8px rgba(120,60,90,.2);transform:rotate(-4deg);}
.bp-stk.correct{background:#2FBF71}.bp-stk.wrong{background:#FF9F43;transform:rotate(3deg)}.bp-stk.hint{background:#FFC93C;color:#5A3B00}
.bp-stamp{display:inline-block;border:3px solid var(--mag);color:var(--mag);border-radius:14px;padding:2px 12px;
 font-family:var(--hand-en);font-size:1.7rem;transform:rotate(-10deg);background:rgba(255,255,255,.9);}

/* Axo feedback */
.bp-fb{display:flex;gap:12px;align-items:center;border-radius:18px;padding:12px 16px;margin:8px 0 4px;border:2px solid;}
.bp-fb.correct{background:#EAF8EF;border-color:#BFE8CC}.bp-fb.wrong{background:#FFF4E8;border-color:#FFD3A8}.bp-fb.hint{background:#FFF8DB;border-color:#F2DE8A}
.bp-fb .bp-stk{flex:none}.bp-fb .msg{font-weight:700;line-height:1.5;color:var(--ink)}
.bp-clear{display:flex;align-items:center;gap:16px;background:#fff;border:2px solid var(--line);border-radius:22px;padding:16px 22px;box-shadow:0 5px 0 var(--line);margin:10px 0 6px;}.bp-clear b{font-size:1.15rem;font-weight:900}.bp-clear p{margin:2px 0 0;color:var(--ink2);font-weight:700}
.bp-clear .bp-stamp{margin-left:auto}

/* post-it tips (handwritten, taped, Axo peeking) */
[class*="st-key-postit"]{background:#FFF1A8;border-radius:4px 4px 16px 4px;padding:16px 16px 8px;transform:rotate(-1.5deg);
 box-shadow:0 8px 14px rgba(120,60,90,.16);max-width:400px;position:relative;margin:16px 0 12px;overflow:visible;}
[class*="st-key-postit"]::before{content:"";position:absolute;top:-11px;left:50%;width:80px;height:22px;margin-left:-40px;
 background:rgba(247,182,210,.8);border-radius:2px;transform:rotate(3deg);z-index:2;}
.pi-t{font-family:var(--hand);font-size:1.35rem;font-weight:700;color:#4A2A12;line-height:1.25;}
.pi-k{font-family:var(--hand);font-size:1.2rem;color:#8A5A2B;margin-top:4px;line-height:1.3;}
[class*="st-key-postit"] .stButton>button{min-height:30px;padding:2px 14px;font-family:var(--hand);font-size:1.15rem;font-weight:700;
 background:#fff;border:none;color:var(--mag);box-shadow:0 3px 0 #E8D27A;}

/* Axo dock: one fixed spot, reacts to activities */
.bp-dock{position:fixed;right:22px;bottom:16px;z-index:999;width:128px;pointer-events:none;}
.bp-dock .ax{animation:axbob 2.8s ease-in-out infinite;}
.bp-dock.correct .ax,.bp-dock.celebrate .ax{animation:axjump .7s ease-out 2;}
.bp-dock.wrong .ax{animation:axshake .45s ease-in-out 2;}
@keyframes axbob{50%{transform:translateY(-6px)}}
@keyframes axjump{30%{transform:translateY(-22px) scale(1.04)}60%{transform:translateY(0)}80%{transform:translateY(-6px)}}
@keyframes axshake{25%{transform:translateX(-7px) rotate(-4deg)}75%{transform:translateX(7px) rotate(4deg)}}
.bp-say-bubble{position:absolute;right:96px;bottom:104px;width:max-content;max-width:230px;background:#fff;border:2px solid var(--line);
 border-radius:18px 18px 4px 18px;padding:8px 14px;font-family:var(--hand);font-size:1.25rem;font-weight:700;line-height:1.25;color:var(--ink);
 box-shadow:0 4px 0 var(--line);animation:saypop 5s ease forwards;}
.bp-dock.correct .bp-say-bubble,.bp-dock.celebrate .bp-say-bubble{color:#1E9E5A}.bp-dock.wrong .bp-say-bubble{color:#E07B1A}
@keyframes saypop{0%{opacity:0;transform:scale(.8)}8%{opacity:1;transform:scale(1)}85%{opacity:1}100%{opacity:0}}
@media (max-width:760px){.bp-dock{width:84px;right:10px;bottom:8px}.bp-say-bubble{right:66px;bottom:70px;font-size:1.05rem}}

/* landing */
.bp-hero h1{font-size:2.6rem;line-height:1.05;font-weight:900;margin:6px 0 10px;padding:0;}
.bp-hero h1 em{font-style:normal;color:var(--mag);}
.bp-hero p{color:var(--ink2);font-size:1.02rem;max-width:36ch;font-weight:700;}
.bp-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;}
.bp-chip{display:flex;align-items:center;gap:6px;background:#fff;border:2px solid var(--line);border-radius:999px;padding:6px 13px;font-size:.88rem;font-weight:800;color:var(--ink);box-shadow:0 3px 0 var(--line);}
.bp-chip span{color:var(--mag);display:flex;}
.bp-say{font-family:var(--hand);font-size:1.3rem;color:var(--mag);margin-top:2px;}
.bp-prize{text-align:center}.bp-prize .s{display:inline-flex;width:76px;height:76px;border-radius:22px;align-items:center;justify-content:center;background:#fff;
 box-shadow:0 0 0 2px #F3E3EC,0 6px 10px rgba(120,60,90,.16);transform:rotate(-4deg)}
.bp-prize .s.off{filter:grayscale(1);opacity:.35}
.bp-prize b{display:block;margin-top:10px;font-weight:900}.bp-prize small{color:var(--ink2);font-weight:700}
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
        react("celebrate", f"{dict(PARTY_ITEMS)[item]} 획득!" if item else "미션 클리어!")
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
        items = "".join(f'<div class="bp-item{"" if k in got else " off"}" title="{label}">{axo.item(k, 32)}</div>'
                        for k, label in PARTY_ITEMS)
        rows = "".join(
            f'<li class="{"on" if k in ss.done else ""}"><span class="d">{icon_svg("check", 13) if k in ss.done else i}</span>{label}'
            f'{"<span class=clr>clear!</span>" if k in ss.done else ""}</li>'
            for i, (k, label, *_) in enumerate(MISSIONS, 1))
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
        if st.button("알겠어!", key=f"pi_{key}"):
            ss.tips_seen.add(key)
            st.rerun()


# ---------------------------------------------------------------- Axo feedback
def _md(text: str) -> str:
    """Escape text and keep **bold**."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", _h.escape(text))


def feedback(kind: str, text: str) -> None:
    """kind: correct | wrong | hint. A sticker word + message (Axo reacts in the dock)."""
    word = {"correct": "Nice!", "wrong": "Almost!", "hint": "Hint"}[kind]
    html(f'<div class="bp-fb {kind}"><span class="bp-stk {kind}">{word}</span><div class="msg">{_md(text)}</div></div>')


def clear_banner(title: str = "Mission Clear!", sub: str = "") -> None:
    html(f'<div class="bp-clear"><div><b>{title}</b><p>{sub}</p></div><div class="bp-stamp">Clear!</div></div>')


# ---------------------------------------------------------------- Axo dock (fixed bottom-right)
LINES = {
    "correct": ["Nice! 정답이야!", "완벽해!", "좋아, 그거야!", "역시 잘하네!"],
    "wrong": ["괜찮아, 다시 보자!", "아깝다! 정답을 확인해 봐.", "틀려도 괜찮아!"],
    "hint": ["힌트를 보고 한 번 더!", "음... 힌트를 읽어 봐!", "거의 다 왔어!"],
    "celebrate": ["미션 클리어!", "파티 아이템 획득!", "최고야!"],
}


def react(mood: str, line: str = "") -> None:
    """Make Axo react on the next render (call right before st.rerun())."""
    st.session_state["_axo"] = (mood, line or random.choice(LINES.get(mood, [""])))


def dock() -> None:
    """Axo stands in one fixed spot and shows the latest reaction once."""
    mood, line = st.session_state.pop("_axo", ("default", ""))
    art = {"hint": "think"}.get(mood, mood)
    bubble = f'<div class="bp-say-bubble">{_h.escape(line)}</div>' if line else ""
    html(f'<div class="bp-dock {mood}">{bubble}<div class="ax">{axo.svg(art)}</div></div>')


def prize(key: str, label: str, got: bool, note: str) -> str:
    return (f'<div class="bp-prize"><div class="s{"" if got else " off"}">{axo.item(key, 54)}</div>'
            f'<b>{label}</b><small>{note}</small></div>')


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
                    react("correct")
                    st.rerun()
                else:
                    q["att"] += 1
                    if q["att"] >= 2:
                        q.update(done=True)
                    react("wrong" if q["att"] >= 2 else "hint")
                    st.rerun()
            if q["att"] == 1:
                feedback("hint", hint)
        else:
            if q["correct"]:
                feedback("correct", f"Correct! {explain}")
            else:
                feedback("wrong", f"The answer is **{answer}**. {explain}")
            if on_reveal:
                on_reveal()
    return q["done"]


def record(qid: str, correct: bool, first: bool) -> None:
    """Save a result from a custom activity (typing, ordering...) in the same format as ask()."""
    st.session_state.qs[qid] = {"att": 0 if first else 1, "done": True, "first": first, "correct": correct}
    react("correct" if correct else "wrong")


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
const x=c.getContext('2d'),cols=['#C0157A','#F7B6D2','#FFC93C','#F06AA8','#FFE4F0'];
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
                    react("correct")
                    st.rerun()
                else:
                    q["att"] += 1
                    if q["att"] >= 2:
                        q.update(done=True)
                    react("wrong" if q["att"] >= 2 else "hint")
                    st.rerun()
            if q["att"] == 1:
                feedback("hint", hint)
        elif q["correct"]:
            feedback("correct", f"Correct! {explain}")
        else:
            feedback("wrong", f"The answer is **{answers[0]}**. {explain}")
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
        if key in st.session_state.done:
            item = MISSION[key][4]
            clear_banner(f"{MISSION[key][1]} clear!",
                         f"New party item: {dict(PARTY_ITEMS)[item]}" if item else "Great job! On to the next mission.")
        st.write("")
        next_button(key)
    dock()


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
button,select{{font:800 13px/1 Nunito,-apple-system,Segoe UI,Roboto,sans-serif;height:32px;border-radius:12px;border:2px solid {LINE};
 background:#fff;color:{INK};padding:0 12px;display:inline-flex;align-items:center;gap:6px;cursor:pointer;margin-right:6px;box-shadow:0 3px 0 {LINE}}}
button:active{{transform:translateY(2px);box-shadow:0 1px 0 {LINE}}}
button:hover{{color:{MAG}}} #p{{background:{MAG};border-color:{MAG};color:#fff;box-shadow:0 3px 0 {MAG_DARK}}}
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
