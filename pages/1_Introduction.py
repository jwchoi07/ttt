"""Mission 1 — Introduction: guess the common keyword from three countries' scenes."""

from pathlib import Path

import streamlit as st

import data
import ui

ui.setup("intro")
ss = st.session_state

# Simple line drawings used until real photos are added in data.CUSTOMS[i]["image"]
ART = {
    "Mexico": '<path d="M40 6v10"/><path d="M28 18 40 14l12 4 6 12-6 12H28l-6-12z" fill="#FBE8F2"/>'
              '<path d="M30 42l-4 14M40 42v16M50 42l4 14"/><path d="M66 20 56 50" stroke="#8E8E93"/>',
    "Korea": '<path d="M12 38h56a28 22 0 0 1-56 0z" fill="#fff"/><path d="M20 38c4-6 8 6 12 0s8 6 12 0 8 6 12 0"/>'
             '<path d="M30 28c0-4 4-4 4-8M40 28c0-4 4-4 4-8M50 28c0-4 4-4 4-8" stroke="#8E8E93"/>',
    "China": '<path d="M12 40h56a28 20 0 0 1-56 0z" fill="#fff"/><path d="M24 40c2-10 6-14 6-24M34 40c0-12 4-16 4-26M44 40c0-10 4-14 4-22"/>'
             '<path d="M54 6 42 32M62 8 48 32" stroke="#8E8E93"/>',
}


def art(country: str) -> str:
    return (f'<svg viewBox="0 0 80 64" width="100%" height="130" fill="none" stroke="#C0157A" stroke-width="2.2" '
            f'stroke-linecap="round" stroke-linejoin="round">{ART.get(country, "")}</svg>')


with st.container(key="card_goals"):
    ui.html('<div class="bp-label">TODAY\'S LEARNING GOALS</div>')
    for i, g in enumerate(data.GOALS, 1):
        ui.html(f'<div style="font-size:1.08rem;margin:4px 0"><b style="color:#C0157A">0{i}.</b> {g}</div>')

st.subheader("세 나라의 특별한 풍습 살펴보기", anchor=False)
st.caption("각 장면이 어떤 날의 모습인지 추측해 보세요. 'Hint'를 누르면 설명이 나와요.")
ui.postit("intro_cards", "Look at the three scenes. What special day are they?",
          "세 장면을 보고 어떤 날인지 추측해 보세요.")

ui.html('<style>[class*="st-key-card_custom"] img{border-radius:14px;aspect-ratio:1/1;object-fit:cover}</style>')
cols = st.columns(3)
for i, (col, c) in enumerate(zip(cols, data.CUSTOMS), 1):
    with col.container(key=f"card_custom_{i}"):
        photo = Path(__file__).resolve().parent.parent / c["image"] if c["image"] else None
        if photo and photo.exists():
            st.image(str(photo), width="stretch")
        else:
            ui.html(f'<div style="background:#F6F6F8;border-radius:14px;padding:8px">{art(c["country"])}</div>')
        st.markdown(f"**장면 {i} · {c['country']}**")
        st.caption(c["scene"])
        if st.toggle("Hint", key=f"hint_{i}"):
            st.info(c["hint"], icon=":material/lightbulb:")

st.write("")
st.subheader("공통 키워드 찾기", anchor=False)
done = ui.ask_text("intro_kw", "<b>이 장면들이 공통으로 담고 있는 키워드는 무엇일까요?</b> (한글 또는 영어)",
                   [data.KEYWORD["answer"]] + data.KEYWORD["accept"], data.KEYWORD["hint"], "세 장면 모두 생일 축하 풍습이에요!",
                   placeholder="공통 키워드를 입력하세요")
if done:
    ui.complete("intro")

ui.finish("intro")
