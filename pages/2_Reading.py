"""Mission 2 — Reading: story video, script with clickable words, audio, translation, bonus script, quiz."""

import html as htmlmod
import json
import re

import streamlit as st
import streamlit.components.v1 as components

import data
import ui

ui.setup("reading")
ss = st.session_state
TOKEN = re.compile(r"\[(v|g):([^|\]]+)\|([^|\]]+)\|([^\]]+)\]")


def plain(text: str) -> str:
    return TOKEN.sub(lambda m: m.group(2), text)


def script_component(text: str, ko: str, title: str = "", height: int = 520):
    """Script with clickable key words (magenta) and grammar (gray), whole-text audio with speed, translation."""
    def span(m):
        kind, shown, label, detail = m.groups()
        return (f'<span class="{"vw" if kind == "v" else "gw"}" data-say="{htmlmod.escape(shown)}" '
                f'data-label="{htmlmod.escape(label)}" data-detail="{htmlmod.escape(detail)}" '
                f'data-kind="{kind}">{htmlmod.escape(shown)}</span>')
    body = TOKEN.sub(span, htmlmod.escape(text, quote=False).replace("&lt;", "<").replace("&gt;", ">"))
    head = f'<div class="ttl">{htmlmod.escape(title)}</div>' if title else ""
    full = json.dumps(plain(text))
    components.html(f"""
<html><head><style>
body{{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;color:#1C1C1E;background:transparent}}
.bar{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px}}
button{{font:600 13px inherit;font-family:inherit;height:34px;border-radius:10px;border:1px solid #D1D1D6;background:#fff;color:#1C1C1E;padding:0 12px;cursor:pointer}}
button:hover{{border-color:#C0157A;color:#C0157A}}
#play{{background:#C0157A;border-color:#C0157A;color:#fff}}
.sp button{{height:30px;padding:0 10px}} .sp .on{{background:#1C1C1E;color:#fff;border-color:#1C1C1E}}
.legend{{font-size:12px;color:#6E6E73;margin-left:auto}}
.legend b{{font-weight:600}}
.box{{background:#fff;border:1px solid #E3E3E8;border-radius:16px;padding:18px 20px;font-size:17px;line-height:1.95}}
.ttl{{font-weight:700;color:#C0157A;margin-bottom:6px}}
.vw{{border-bottom:2px dotted #C0157A;font-weight:600;cursor:pointer}}
.gw{{background:#EDEDF1;border-radius:5px;padding:0 4px;font-weight:600;cursor:pointer}}
.vw.on,.gw.on{{background:#FBE8F2;color:#9A0F61}}
.ko{{display:none;margin-top:10px;background:#F6F6F8;border-radius:12px;padding:12px 14px;font-size:15px;line-height:1.8;color:#3A3A3C}}
.banner{{margin-top:10px;border:1px solid #E3E3E8;background:#FAFAFB;border-radius:12px;padding:10px 14px;font-size:15px;min-height:22px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}}
.tag{{font-size:11px;font-weight:700;padding:2px 8px;border-radius:999px;background:#FBE8F2;color:#C0157A}}
.tag.g{{background:#EDEDF1;color:#55555B}}
</style></head><body>
<div class="bar">
 <button id="play">Listen to all</button>
 <span class="sp"><button data-r="0.7">0.7x</button><button data-r="0.92" class="on">0.9x</button><button data-r="1.15">1.1x</button></span>
 <button id="ko">한글 해석 보기</button>
 <span class="legend"><b style="border-bottom:2px dotted #C0157A">key word</b> · <b style="background:#EDEDF1;padding:0 4px;border-radius:4px">grammar</b> · tap to learn</span>
</div>
<div class="box">{head}{body}</div>
<div class="ko" id="kobox">{htmlmod.escape(ko)}</div>
<div class="banner" id="banner"><span style="color:#6E6E73">밑줄 친 단어나 회색 문법 표현을 누르면 품사·뜻을 보고 발음을 들을 수 있어요.</span></div>
<script>
let rate=0.92, reading=false;
const say=(t,r)=>{{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='en-US';u.rate=r||0.9;
 const v=speechSynthesis.getVoices().find(v=>/en[-_]US/i.test(v.lang));if(v)u.voice=v;u.onend=()=>{{reading=false;play.textContent='Listen to all'}};speechSynthesis.speak(u);}};
const play=document.getElementById('play');
play.onclick=()=>{{if(reading){{speechSynthesis.cancel();reading=false;play.textContent='Listen to all';return}}
 say({full},rate);reading=true;play.textContent='Stop';}};
document.querySelectorAll('.sp button').forEach(b=>b.onclick=()=>{{rate=parseFloat(b.dataset.r);
 document.querySelectorAll('.sp button').forEach(x=>x.classList.remove('on'));b.classList.add('on')}});
document.getElementById('ko').onclick=e=>{{const k=document.getElementById('kobox');const show=k.style.display!=='block';
 k.style.display=show?'block':'none';e.target.textContent=show?'한글 해석 숨기기':'한글 해석 보기'}};
let cur=null;
document.querySelectorAll('.vw,.gw').forEach(el=>el.onclick=()=>{{if(cur)cur.classList.remove('on');el.classList.add('on');cur=el;
 const g=el.dataset.kind==='g';
 document.getElementById('banner').innerHTML=`<span class="tag ${{g?'g':''}}">${{g?'문법':'단어'}}</span><b>${{el.dataset.label}}</b><span>${{el.dataset.detail}}</span><button id="again">다시 듣기</button>`;
 document.getElementById('again').onclick=()=>say(el.dataset.say);say(el.dataset.say);}});
</script></body></html>""", height=height, scrolling=True)


# ---------------------------------------------------------------- story video / slides
with st.container(key="card_story"):
    ui.html('<div class="bp-label">STORY VIDEO</div>')
    if data.VIDEO_URL:
        st.video(data.VIDEO_URL)
    else:
        ss.setdefault("scene", 0)
        title, text = data.SCENES[ss.scene]
        ui.html(f'<div style="text-align:center;padding:18px 10px"><div class="bp-badge hard">{title}</div>'
                f'<div style="font-size:1.08rem;margin-top:10px">{text}</div></div>')
        a, b, c = st.columns([1, 1, 1])
        if a.button("Previous", icon=":material/arrow_back:", width="stretch"):
            ss.scene = (ss.scene - 1) % len(data.SCENES); st.rerun()
        b.markdown(f"<div style='text-align:center;padding-top:8px;color:#6E6E73'>{ss.scene + 1} / {len(data.SCENES)}</div>",
                   unsafe_allow_html=True)
        if c.button("Next", icon=":material/arrow_forward:", width="stretch", type="primary"):
            ss.scene = (ss.scene + 1) % len(data.SCENES); st.rerun()

# ---------------------------------------------------------------- script
st.subheader("Script: Happy Birthday Around the World", anchor=False)
ui.postit("reading_words", "Tap an underlined word or a gray grammar word to see its meaning and hear it.",
          "밑줄 단어나 회색 문법 표현을 누르면 뜻과 발음이 나와요. 맨 위에서 전체 듣기와 속도 조절도 할 수 있어요.")
t_main, t_bonus = st.tabs([":material/menu_book: Script", ":material/add_notes: Bonus Script"])
with t_main:
    script_component(data.MAIN_SCRIPT, data.MAIN_KO, height=560)
with t_bonus:
    st.caption("본문에 없는 단어(hang, surprise, cut, blow out, remind)를 이 글에서 익혀요.")
    script_component(data.BONUS_SCRIPT, data.BONUS_KO, title=data.BONUS_TITLE, height=470)

# ---------------------------------------------------------------- quiz
st.write("")
st.subheader("Quiz", anchor=False)
st.caption("한 번 틀리면 힌트, 두 번 틀리면 정답과 해설이 나와요. 정답을 확인하면 본문의 근거 문장이 표시돼요.")
script_plain = plain(data.MAIN_SCRIPT)


def evidence(ev: str):
    def show():
        i = script_plain.find(ev)
        if i < 0:
            return
        start = max(script_plain.rfind(".", 0, i) + 1, 0)
        end = script_plain.find(".", i + len(ev))
        end = len(script_plain) if end < 0 else end + 1
        sent = script_plain[start:end].strip()
        marked = htmlmod.escape(sent).replace(htmlmod.escape(ev), f'<span class="bp-ev">{htmlmod.escape(ev)}</span>')
        ui.html(f'<div style="font-size:.95rem;line-height:1.8;margin-top:4px;color:#3A3A3C"><b>근거</b> · {marked}</div>')
    return show


for n, item in enumerate(data.READING_QUIZ, 1):
    ui.ask(item["id"], f'Q{n} · {item["type"]}  \n{item["prompt"]}', item["options"], item["answer"],
           item["hint"], item["explain"], horizontal=len(item["options"]) == 2, on_reveal=evidence(item["ev"]))

if ui.all_done([q["id"] for q in data.READING_QUIZ]):
    ui.complete("reading")
    right, total = ui.accuracy("reading_")
    st.success(f"Reading mission complete! First-try score {right} / {total}", icon=":material/celebration:")

ui.finish("reading")
