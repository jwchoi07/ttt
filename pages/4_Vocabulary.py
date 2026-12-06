"""Mission 4 — Vocabulary: flashcards, E-K matching, spelling rain game, context fill-in."""

import json
import random

import streamlit as st

import data
import ui

ui.setup("vocab")
ss = st.session_state
WORDS = data.VOCAB

ui.postit("vocab_tabs", "Study the flashcards first, then play the three games in the other tabs.",
          "먼저 플래시 카드로 공부하고, 다른 탭의 게임 세 가지를 해 보세요.")
t_cards, t_match, t_rain, t_ctx = st.tabs([":material/style: Flashcards", ":material/join: Matching",
                                           ":material/keyboard: Spelling game", ":material/edit_note: Context"])

# ---------------------------------------------------------------- flashcards
with t_cards:
    ss.setdefault("fc_i", 0)
    ss.setdefault("fc_back", False)
    v = WORDS[ss.fc_i]
    st.caption("카드를 뒤집으면 품사·뜻·예문을 보고 발음을 들을 수 있어요.")
    with st.container(key="card_flash"):
        ui.html(f'<div class="bp-label">{ss.fc_i + 1} / {len(WORDS)}</div>')
        if not ss.fc_back:
            ui.html(f'<div style="text-align:center;padding:52px 0;font-size:2.8rem;font-weight:700;letter-spacing:-.02em">{v["word"]}</div>')
        else:
            ui.html(f'<div style="text-align:center;padding:20px 0 8px"><span class="bp-badge hard">{v["pos"]}</span>'
                    f'<div style="font-size:1.7rem;font-weight:700;margin-top:8px">{v["ko"]}</div>'
                    f'<div style="color:#55555B;margin-top:10px;font-size:1.08rem">{v["ex"]}</div></div>')
            # word + example audio buttons, centered under the card
            ui.embed(f"""
<html><body style="margin:0;background:transparent;font-family:-apple-system,Segoe UI,Roboto,sans-serif">
<style>
.row{{display:flex;justify-content:center;gap:10px}}
button{{font:600 13px -apple-system,Segoe UI,Roboto,sans-serif;height:34px;border-radius:10px;border:1px solid #C0157A;
 background:#C0157A;color:#fff;padding:0 14px;display:inline-flex;align-items:center;gap:6px;cursor:pointer}}
button.alt{{background:#fff;color:#C0157A}}
</style>
<div class="row">
 <button id="w"><svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><path d="M7 4.5v15l13-7.5z"/></svg>Word</button>
 <button id="e" class="alt"><svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><path d="M7 4.5v15l13-7.5z"/></svg>Example</button>
</div>
<script>
const say=t=>{{speechSynthesis.cancel();const u=new SpeechSynthesisUtterance(t);u.lang='en-US';u.rate=0.9;
 const v=speechSynthesis.getVoices().find(v=>/en[-_]US/i.test(v.lang));if(v)u.voice=v;speechSynthesis.speak(u);}};
document.getElementById('w').onclick=()=>say({json.dumps(v["word"])});
document.getElementById('e').onclick=()=>say({json.dumps(v["ex"])});
</script></body></html>""", 42)
        b1, b2, b3 = st.columns(3)
        if b1.button("Previous", icon=":material/arrow_back:", width="stretch"):
            ss.fc_i = (ss.fc_i - 1) % len(WORDS); ss.fc_back = False; st.rerun()
        if b2.button("Flip", icon=":material/flip:", type="primary", width="stretch"):
            ss.fc_back = not ss.fc_back; st.rerun()
        if b3.button("Next", icon=":material/arrow_forward:", width="stretch"):
            ss.fc_i = (ss.fc_i + 1) % len(WORDS); ss.fc_back = False; st.rerun()

# ---------------------------------------------------------------- matching (click English, then Korean)
with t_match:
    st.caption("영어 단어를 누른 뒤 알맞은 한국어 뜻을 누르세요. 5쌍을 모두 연결하면 완료!")
    if "mt_pairs" not in ss or st.session_state.get("_new_match"):
        sample = random.sample(WORDS, 5)
        ss.mt_pairs = sample
        ss.mt_en = random.sample([w["word"] for w in sample], 5)
        ss.mt_ko = random.sample([w["word"] for w in sample], 5)
        ss.mt_done, ss.mt_sel, ss.mt_miss, ss.mt_msg = set(), None, 0, ""
        ss.pop("_new_match", None)
    meaning = {w["word"]: w["ko"] for w in WORDS}

    def pick_en(w):
        ss.mt_sel, ss.mt_msg = w, ""

    def pick_ko(w):
        if ss.mt_sel is None:
            ss.mt_msg = "먼저 왼쪽의 영어 단어를 고르세요."
        elif ss.mt_sel == w:
            ss.mt_done.add(w); ss.mt_sel = None; ss.mt_msg = "ok"; ss["_cheer"] = True
        else:
            ss.mt_miss += 1; ss.mt_msg = f"“{ss.mt_sel}”의 뜻이 아니에요. 다시 골라 보세요."; ss.mt_sel = None

    with st.container(key="card_match"):
        left, right = st.columns(2)
        for w in ss.mt_en:
            left.button(w, key=f"mte_{w}", width="stretch", disabled=w in ss.mt_done,
                        type="primary" if ss.mt_sel == w else "secondary", on_click=pick_en, args=(w,))
        for w in ss.mt_ko:
            right.button(meaning[w], key=f"mtk_{w}", width="stretch", disabled=w in ss.mt_done,
                         on_click=pick_ko, args=(w,))
        if ss.mt_msg and ss.mt_msg != "ok":
            st.warning(ss.mt_msg, icon=":material/info:")
        if len(ss.mt_done) == 5:
            if "vocab_match" not in ss.qs:
                ui.record("vocab_match", True, ss.mt_miss == 0)
            st.success(f"5개 단어 매칭 완료! (틀린 횟수 {ss.mt_miss})", icon=":material/check_circle:")
        if st.button("New set", icon=":material/shuffle:"):
            ss["_new_match"] = True; st.rerun()

# ---------------------------------------------------------------- spelling rain game (runs in the browser)
with t_rain:
    st.caption("내려오는 한국어 뜻을 보고 영어 스펠링을 입력한 뒤 Enter! 60초 동안 몇 개를 맞힐 수 있을까요?")
    words = json.dumps([{"w": w["word"], "k": w["ko"]} for w in WORDS], ensure_ascii=False)
    ui.embed(f"""
<html><body style="margin:0;font-family:-apple-system,Segoe UI,Roboto,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;background:transparent">
<style>
.top{{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}}
button{{font:600 14px inherit;font-family:inherit;height:36px;border-radius:10px;border:1px solid #C0157A;background:#C0157A;color:#fff;padding:0 14px;cursor:pointer}}
.t{{font-weight:700;color:#1C1C1E}} .t span{{color:#C0157A}}
#arena{{position:relative;height:250px;background:#fff;border:1px solid #E3E3E8;border-radius:16px;overflow:hidden}}
.w{{position:absolute;background:#FBE8F2;color:#9A0F61;font-weight:700;padding:6px 12px;border-radius:999px;white-space:nowrap}}
input{{width:100%;box-sizing:border-box;margin-top:10px;height:42px;border-radius:12px;border:1px solid #D1D1D6;padding:0 14px;font-size:16px}}
input:focus{{outline:2px solid #FBE8F2;border-color:#C0157A}}
.msg{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:700;color:#1C1C1E;text-align:center}}
</style>
<div class="top"><div class="t">Time <span id="time">60</span>s · Score <span id="score">0</span></div><button id="go">Start (60s)</button></div>
<div id="arena"><div class="msg" style="color:#8E8E93;font-size:16px">Press Start</div></div>
<input id="inp" placeholder="Type the English word and press Enter" disabled>
<script>
const W={words};let left=60,score=0,tick=null,clock=null;
const arena=document.getElementById('arena'),inp=document.getElementById('inp');
function spawn(){{const it=W[Math.floor(Math.random()*W.length)];const d=document.createElement('div');d.className='w';
 d.textContent=it.k;d.dataset.w=it.w.toLowerCase();d.style.left=(5+Math.random()*60)+'%';d.style.top='0px';arena.appendChild(d);}}
document.getElementById('go').onclick=()=>{{clearInterval(tick);clearInterval(clock);arena.innerHTML='';left=60;score=0;
 time.textContent=60;document.getElementById('score').textContent=0;inp.disabled=false;inp.value='';inp.focus();let n=0;spawn();
 tick=setInterval(()=>{{n++;if(n%25===0)spawn();arena.querySelectorAll('.w').forEach(e=>{{const t=parseFloat(e.style.top)+2.2;e.style.top=t+'px';if(t>220)e.remove();}});}},90);
 clock=setInterval(()=>{{left--;time.textContent=left;if(left<=0){{clearInterval(tick);clearInterval(clock);inp.disabled=true;
 arena.innerHTML=`<div class="msg">Time's up!<br>You got ${{score}} words.</div>`;}}}},1000);}};
inp.onkeydown=e=>{{if(e.key!=='Enter')return;const v=inp.value.trim().toLowerCase();inp.value='';
 for(const el of arena.querySelectorAll('.w')){{if(el.dataset.w===v){{el.remove();score++;document.getElementById('score').textContent=score;break;}}}}}};
</script></body></html>""", 360)

# ---------------------------------------------------------------- context fill-in
with t_ctx:
    st.caption("한글 해석을 읽고 영어 문장의 빈칸에 알맞은 단어를 입력하세요.")
    for n, item in enumerate(data.CONTEXT_QUIZ, 1):
        ui.ask_text(item["id"], f'<div style="color:#6E6E73;font-size:.9rem">{item["ko"]}</div>'
                                f'<div style="font-weight:700;font-size:1.05rem;margin:4px 0 6px">{n}. {item["sentence"]}</div>',
                    [item["answer"]] + item.get("also", []), f'“{item["answer"][0]}”로 시작해요 ({len(item["answer"])}글자).',
                    placeholder="영어 단어")

if "vocab_match" in ss.qs and ui.all_done([x["id"] for x in data.CONTEXT_QUIZ]):
    ui.complete("vocab")
    st.success("Vocabulary mission complete!", icon=":material/celebration:")

ui.finish("vocab")
