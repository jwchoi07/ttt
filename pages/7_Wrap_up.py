"""Mission 7 — Wrap-up: a big chalkboard with 8 blanks to fill, then the party result."""

import streamlit as st

import data
import ui

ui.setup("review")
ss = st.session_state


def blank(n: int) -> str:
    q = ss.qs.get(f"review_{n}", {})
    if q.get("done"):
        return f'<span class="cb solved">{data.CHALK[n]["answer"]}</span>'
    return f'<span class="cb">{data.CIRCLED[n]}</span>'


ui.html("""<style>
.chalk{background:#2E3134;border:12px solid #8E8E93;border-radius:22px;padding:26px 30px;color:#F2F2F2;
 background-image:radial-gradient(rgba(255,255,255,.035) 1px,transparent 1px);background-size:6px 6px;
 font-size:1.12rem;line-height:2.1;box-shadow:0 10px 24px rgba(0,0,0,.10)}
.chalk h3{color:#fff;margin:0 0 6px;font-size:1.5rem}
.chalk h4{color:#F4A3CB;margin:16px 0 2px;font-size:1.08rem}
.chalk .sub{color:#C7C7CC;font-size:.88rem}
.cb{display:inline-block;min-width:44px;text-align:center;border-bottom:2px dashed #F4A3CB;color:#F4A3CB;font-weight:700;padding:0 6px}
.cb.solved{border-bottom:2px solid #fff;color:#fff;background:rgba(244,163,203,.18);border-radius:6px 6px 0 0}
.tray{height:12px;background:#6E6E73;border-radius:0 0 10px 10px;margin:0 40px 18px}
</style>""")

ui.html(f"""<div class="chalk">
<h3>Today's Lesson Summary</h3><div class="sub">아래에서 빈칸 번호를 골라 문제를 풀면 칠판이 채워져요.</div>
<h4>1. 세계의 특별한 생일 풍습</h4>
• 독일: 생일을 미리( {blank(1)} ) 축하하면 나쁜 운( {blank(2)} )이 온다.<br>
• 한국: 어머니를 기억하며 아침에 {blank(3)} 을 먹는다.<br>
• 중국: 장수(a long {blank(4)} )를 바라며 긴 국수를 자르지 않고 먹는다.
<h4>2. 핵심 문법 (Grammar)</h4>
• 의문사(When, What, Why)는 문장의 맨 {blank(5)} 에 오며, Why 질문에는 {blank(6)} 로 대답한다.<br>
• 개수·나이는 <b>기수</b>, 날짜(July {blank(7)} )는 <b>서수</b>로 표현한다.
<h4>3. 주제 글쓰기 (Writing)</h4>
• {blank(8)} → 본론 → 결론 구조로 외국 친구의 편지에 답장을 작성한다.
</div><div class="tray"></div>""")

ui.postit("wrap_board", "Pick a blank number below and answer it. Fill all eight to finish the lesson!",
          "아래에서 빈칸 번호를 골라 문제를 풀어요. 8개를 모두 채우면 수업 완료!")

left_nums = [n for n in data.CHALK if not ss.qs.get(f"review_{n}", {}).get("done")]
solved = 8 - len(left_nums)
st.progress(solved / 8, text=f"{solved} / 8 blanks filled")

if left_nums:
    cur = next((k for k, v in data.CIRCLED.items() if v == ss.get("chalk_pick")), None)
    if cur is None or ss.qs.get(f"review_{cur}", {}).get("done"):
        ss.chalk_pick = data.CIRCLED[left_nums[0]]  # jump to the next empty blank
    pick = st.segmented_control("Choose a blank", [data.CIRCLED[n] for n in data.CHALK], key="chalk_pick")
    n = next((k for k, v in data.CIRCLED.items() if v == pick), left_nums[0])
    item = data.CHALK[n]
    ui.ask(f"review_{n}", item["q"], item["options"], item["answer"], "칠판의 앞뒤 문장을 다시 읽어 보세요.",
           "칠판에 채워졌어요!", horizontal=True)
else:
    ui.complete("review")
    st.success("칠판을 모두 채웠어요. 수업 완료!", icon=":material/celebration:")

# ---------------------------------------------------------------- party result
st.subheader("Your party", anchor=False)
got = ui.items_earned()
cols = st.columns(4)
for col, (key, label) in zip(cols, ui.PARTY_ITEMS):
    with col.container(key=f"card_res_{key}"):
        ui.html(f'<div class="bp-tile" style="{"" if key in got else "background:#F2F2F4;color:#C7C7CC"}">{ui.icon_svg(key, 24)}</div>'
                f'<div style="margin-top:8px;font-weight:600">{label}</div>'
                f'<div style="color:#6E6E73;font-size:.85rem">{"Collected" if key in got else "Missing"}</div>')
if len(got) == 4:
    st.success(f"The party is ready! Great job, {ss.nickname}!", icon=":material/celebration:")
else:
    missing = [label for key, label in ui.PARTY_ITEMS if key not in got]
    st.info(f"아직 없는 아이템: {', '.join(missing)}. 해당 미션을 끝내면 파티가 완성돼요.", icon=":material/info:")

st.subheader("First-try scores", anchor=False)
areas = [("Reading", "reading_"), ("Vocabulary", "vocab_"), ("Wh-questions", "wh_"), ("Ordinal numbers", "ordinal_")]
mcols = st.columns(4)
for col, (label, prefix) in zip(mcols, areas):
    right, total = ui.accuracy(prefix)
    col.metric(label, f"{right} / {total}" if total else "–")

if st.button("수업 완료 축하하기", icon=":material/celebration:", type="primary"):
    ui.fanfare(big=True)

ui.finish("review")
