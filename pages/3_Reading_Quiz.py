"""Mission 3 — Reading Quiz: O/X, T/F and multiple choice (Easy 2 · Medium 2 · Hard 1) with evidence sentences."""

import html as htmlmod
import re

import streamlit as st

import data
import ui

ui.setup("quiz")
TOKEN = re.compile(r"\[(v|g):([^|\]]+)\|([^|\]]+)\|([^\]]+)\]")
script_plain = TOKEN.sub(lambda m: m.group(2), data.MAIN_SCRIPT)

st.caption("한 번 틀리면 힌트, 두 번 틀리면 정답과 해설이 나와요. 정답을 확인하면 본문의 근거 문장이 표시돼요.")
ui.postit("quiz_tip", "Not sure? Go back to the Reading page and read the script again.",
          "헷갈리면 Reading 페이지로 돌아가 지문을 다시 읽어 봐도 돼요.")
st.page_link(ui.MISSION["reading"][2], label="Back to the script", icon=":material/menu_book:")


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
    ui.complete("quiz")
    right, total = ui.accuracy("reading_")
    st.success(f"Quiz complete! First-try score {right} / {total}. You got the candles.", icon=":material/celebration:")

ui.finish("quiz")
