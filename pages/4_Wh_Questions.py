"""Mission 4 — Wh-questions: mini lesson (video/slides) → meaning & word order → choose / arrange / error detective."""

import streamlit as st

import data
import ui

ui.setup("wh")
ss = st.session_state


def slides(key: str, items: list, url: str, title: str):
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


ui.postit("wh_flow", "Watch the mini lesson, read the table, then try the three activities.",
          "미니 강의를 보고 표를 읽은 다음, 아래 세 가지 활동을 해 보세요.")
slides("wh_slide", data.WH_SLIDES, data.WH_VIDEO_URL, "STEP 1 · MINI LESSON")

with st.container(key="card_wh_table"):
    ui.html('<div class="bp-label">STEP 2 · MEANING AND WORD ORDER</div>')
    rows = "".join(f'<tr><td><b>{w}</b></td><td>{m}</td><td><code>{f}</code></td><td>{ex}</td></tr>'
                   for w, m, f, ex in data.WH_TABLE)
    ui.html('<table style="width:100%;border-collapse:collapse;font-size:.95rem;line-height:1.6">'
            '<tr style="color:#6E6E73;text-align:left"><th>의문사</th><th>의미</th><th>어순 공식</th><th>예문 및 대답</th></tr>'
            f'{rows}</table>')

st.subheader("Step 3 · Practice", anchor=False)
t1, t2, t3 = st.tabs([":material/radio_button_checked: 의문사 선택", ":material/reorder: 단어 배열",
                      ":material/search: 오류 찾기"])

with t1:
    st.caption("대답(A)을 보고 빈칸에 알맞은 의문사를 고르세요.")
    for n, item in enumerate(data.WH_CHOOSE, 1):
        ui.ask(item["id"], f'Q{n}. {item["q"]}  \nA. {item["a"]}', ["When", "What", "Why"], item["answer"],
               "대답이 시간인지, 사물·행동인지, 이유인지 보세요.",
               f'{item["q"].replace("___", item["answer"])}', horizontal=True)

with t2:
    st.caption("우리말 뜻에 맞도록 단어 카드를 순서대로 눌러 의문문을 완성하세요.")
    for item in data.WH_ORDER:
        qid, target = item["id"], item["words"]
        ok_key, att_key = f"ord_{qid}", f"att_{qid}"
        ss.setdefault(ok_key, [])
        ss.setdefault(att_key, 0)
        tokens = ui.shuffled(list(enumerate(target)), f"tok_{qid}")
        done = ss.qs.get(qid, {}).get("done")
        with st.container(key=f"card_{qid}"):
            st.markdown(f"**{item['ko']}**")
            built = " ".join(target[i] for i in ss[ok_key])
            ui.html(f'<div style="min-height:46px;border:1px dashed #C7C7CC;border-radius:12px;padding:10px 14px;'
                    f'font-size:1.1rem;font-weight:600;margin:4px 0 10px">{built or "<span style=color:#A1A1A6>단어를 순서대로 누르세요</span>"}</div>')
            if not done:
                cols = st.columns(len(tokens))
                for col, (i, word) in zip(cols, tokens):
                    col.button(word, key=f"{qid}_t{i}", disabled=i in ss[ok_key], width="stretch",
                               on_click=lambda k=ok_key, i=i: ss[k].append(i))
                a, b, c = st.columns([1, 1, 2])
                a.button("Undo", key=f"{qid}_undo", icon=":material/undo:",
                         on_click=lambda k=ok_key: ss[k].pop() if ss[k] else None)
                b.button("Reset", key=f"{qid}_reset", icon=":material/restart_alt:",
                         on_click=lambda k=ok_key: ss[k].clear())
                if c.button("Check", key=f"{qid}_check", type="primary"):
                    if len(ss[ok_key]) < len(target):
                        st.warning("모든 단어를 사용하세요.", icon=":material/touch_app:")
                    else:
                        if [target[i] for i in ss[ok_key]] == target:
                            ui.record(qid, True, ss[att_key] == 0)
                            ss["_cheer"] = True
                        else:
                            ss[att_key] += 1
                            ss[ok_key] = []
                            if ss[att_key] >= 2:
                                ui.record(qid, False, False)
                        st.rerun()
                if ss[att_key] == 1:
                    st.info(f"Hint: “{target[0]}”로 시작하고, 그다음에 do/be를 써요. (의문사 + do/be + 주어 …)",
                            icon=":material/lightbulb:")
            else:
                answer = " ".join(target)
                if ss.qs[qid]["correct"]:
                    st.success(f"정답! {answer}", icon=":material/check_circle:")
                else:
                    st.error(f"정답은 **{answer}**", icon=":material/info:")

with t3:
    st.caption("어순이 틀린 문장을 보고 바르게 고친 문장을 고르세요.")
    for item in data.WH_ERRORS:
        ui.ask(item["id"], f'틀린 문장: ~~{item["wrong"]}~~  \n바르게 고친 문장은?', item["options"], item["answer"],
               "의문사는 맨 앞, 그다음 do/be, 그다음 주어예요.", item["explain"])

ids = [x["id"] for x in data.WH_CHOOSE + data.WH_ORDER + data.WH_ERRORS]
if ui.all_done(ids):
    ui.complete("wh")
    st.success("Wh-question mission complete!", icon=":material/celebration:")

ui.finish("wh")
