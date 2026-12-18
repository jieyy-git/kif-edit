"""Kifayah: a calm simulation that prepares young Malaysian Muslims for the
first 24 hours after a family death. All content comes from
data/scenarios_<state>.json; this file only displays it."""

import streamlit as st

import engine

st.set_page_config(page_title="Kifayah", page_icon=None, layout="centered")

CSS = """
<style>
.block-container {max-width: 720px; padding-top: 2rem;}
.k-card {background: #ffffff; border: 1px solid #dfe6e2; border-radius: 12px;
         padding: 1.1rem 1.2rem; margin-bottom: 0.8rem;}
.k-muted {color: #5f6f68; font-size: 0.9rem;}
.k-tag {display: inline-block; font-size: 0.75rem; padding: 2px 8px;
        border-radius: 999px; margin: 2px 4px 2px 0; border: 1px solid #b9cbc3;
        color: #2f5d50; background: #eef5f2;}
.k-draft {border-color: #e2c48a; color: #7a5a17; background: #fbf4e4;}
.k-result-tepat {border-left: 5px solid #3f7f6a;}
.k-result-kurang_tepat {border-left: 5px solid #c79a3b;}
.k-result-silap {border-left: 5px solid #a86a5c;}
.k-footer {color: #7b8a84; font-size: 0.78rem; margin-top: 2.5rem;
           border-top: 1px solid #e3e9e6; padding-top: 0.6rem;}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

RESULT_LABEL = {
    "tepat": "Langkah yang tepat",
    "kurang_tepat": "Kurang tepat",
    "silap": "Dalam situasi sebenar…",
}

STATES = ["Selangor", "Kuala Lumpur", "Johor", "Pulau Pinang", "Kelantan"]


@st.cache_data
def load():
    return engine.load_state("selangor")


data = load()
ss = st.session_state
defaults = {
    "screen": "home",
    "scenario_id": None,
    "step_index": 0,
    "answers": [],
    "last_choice": None,
    "completed": set(),
    "pre_score": None,
    "post_score": None,
}
for k, v in defaults.items():
    if k not in ss:
        ss[k] = v.copy() if isinstance(v, (set, list)) else v


def go(screen):
    ss.screen = screen


def start_scenario(sid):
    ss.scenario_id = sid
    ss.step_index = 0
    ss.answers = []
    ss.last_choice = None
    ss.screen = "step"


def choose(step, choice):
    ss.answers.append({"step_id": step["id"], "choice_id": choice["id"], "type": choice["type"]})
    ss.last_choice = choice
    ss.screen = "feedback"


def next_step(scenario):
    if ss.step_index + 1 < len(scenario["steps"]):
        ss.step_index += 1
        ss.screen = "step"
    else:
        ss.completed.add(scenario["id"])
        ss.screen = "result"


def source_tags(source_ids, status):
    html = ""
    for sid in source_ids:
        src = data["sources"][sid]
        html += f'<span class="k-tag">{src["kind"].capitalize()}: {src["publisher"]}</span>'
    if not source_ids:
        html += '<span class="k-tag k-draft">Sumber belum ditambah</span>'
    if status == "draft":
        html += '<span class="k-tag k-draft">Draf – belum disahkan</span>'
    return html


def footer():
    st.markdown(
        f'<div class="k-footer">Mazhab {data["mazhab"]}, amalan Malaysia ({data["state"]}). '
        "Rujuk pegawai agama untuk kes khas. Kifayah ialah alat persediaan, "
        "bukan pengganti nasihat pihak berkuasa.</div>",
        unsafe_allow_html=True,
    )


# ---------- screens ----------

def screen_home():
    st.title("Kifayah")
    st.markdown("**Bersedia sebelum ia berlaku.**")
    st.markdown(
        "Jika ahli keluarga meninggal dunia malam ini, adakah anda tahu apa yang perlu "
        "dibuat dahulu? Kifayah ialah *simulasi* yang membawa anda melalui 24 jam pertama "
        "pengurusan jenazah, langkah demi langkah, dengan sumber bagi setiap langkah."
    )
    st.markdown(
        '<div class="k-card k-muted">Ini simulasi untuk persediaan, bukan permainan. '
        "Tiada markah kalah, tiada \"Game Over\". Setiap pilihan diterangkan.</div>",
        unsafe_allow_html=True,
    )
    state = st.selectbox("Negeri", STATES, index=0,
                         format_func=lambda s: s if s == "Selangor" else f"{s} (akan datang)")
    if state != "Selangor":
        st.info("Kandungan negeri ini akan datang. Buat masa ini hanya Selangor (JAIS).")
    c1, c2 = st.columns(2)
    c1.button("Mula simulasi", type="primary", width="stretch",
              on_click=go, args=("pick",), disabled=state != "Selangor")
    c2.button("Semak kesediaan dahulu", width="stretch",
              on_click=go, args=("check",), disabled=state != "Selangor")
    footer()


def screen_pick():
    st.button("← Laman utama", on_click=go, args=("home",))
    st.header("Pilih situasi")
    st.caption("Setiap situasi mengikut laluan yang berbeza. Itulah pengajaran utamanya.")
    for sc in data["scenarios"]:
        done = " · selesai" if sc["id"] in ss.completed else ""
        st.markdown(
            f'<div class="k-card"><b>{sc["title"]}</b>{done}<br>'
            f'<span class="k-muted">{sc["teaser"]} · {len(sc["steps"])} langkah</span></div>',
            unsafe_allow_html=True,
        )
        st.button(f"Mulakan situasi {sc['id']}", key=f"start_{sc['id']}",
                  on_click=start_scenario, args=(sc["id"],))
    st.divider()
    c1, c2 = st.columns(2)
    c1.button("Bandingkan 3 situasi", width="stretch", on_click=go, args=("compare",))
    c2.button("Sumber rujukan", width="stretch", on_click=go, args=("sources",))
    footer()


def screen_step():
    sc = engine.get_scenario(data, ss.scenario_id)
    step = sc["steps"][ss.step_index]
    st.caption(f"{sc['title']} · Langkah {ss.step_index + 1} / {len(sc['steps'])}")
    st.progress((ss.step_index) / len(sc["steps"]))
    if ss.step_index == 0:
        st.markdown(f'<div class="k-card">{sc["intro"]}</div>', unsafe_allow_html=True)
    st.subheader(step["question"])
    for choice in engine.shuffled_choices(step):
        st.button(choice["text"], key=f"{step['id']}_{choice['id']}",
                  width="stretch", on_click=choose, args=(step, choice))
    footer()


def screen_feedback():
    sc = engine.get_scenario(data, ss.scenario_id)
    step = sc["steps"][ss.step_index]
    choice = ss.last_choice
    t = choice["type"]
    st.caption(f"{sc['title']} · Langkah {ss.step_index + 1} / {len(sc['steps'])}")
    st.progress((ss.step_index + 1) / len(sc["steps"]))
    st.markdown(
        f'<div class="k-card k-result-{t}"><b>{RESULT_LABEL[t]}</b><br>'
        f'<span class="k-muted">Pilihan anda: {choice["text"]}</span><br><br>'
        f'{step["feedback"][t]}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="k-card"><b>Langkah yang betul</b><br>{step["correct_step"]}<br><br>'
        f'{source_tags(step["source_ids"], step["status"])}</div>',
        unsafe_allow_html=True,
    )
    with st.expander("Kenapa? Lihat sumber"):
        if step["source_ids"]:
            for sid in step["source_ids"]:
                src = data["sources"][sid]
                st.markdown(f"**{src['title']}** ({src['publisher']})")
                st.write(src["note"])
                if src.get("url"):
                    st.markdown(f"[Buka sumber]({src['url']})")
        else:
            st.write("Langkah ini masih draf. Sumber bertulis daripada pihak berkuasa Malaysia "
                     "akan ditambah dan disemak oleh ustaz sebelum dilancarkan.")
    for card in data.get("awareness_cards", []):
        if card["after_step"] == step["id"]:
            srcs = ", ".join(data["sources"][s]["publisher"] for s in card["source_ids"])
            st.info(f"**{card['title']}** {card['text']}  \n_Sumber: {srcs}_")
    last = ss.step_index + 1 >= len(sc["steps"])
    st.button("Lihat keputusan" if last else "Teruskan", type="primary",
              width="stretch", on_click=next_step, args=(sc,))
    footer()


def screen_result():
    sc = engine.get_scenario(data, ss.scenario_id)
    pct, level, line = engine.readiness([a["type"] for a in ss.answers], sc)
    st.header("Tahap Kesediaan")
    st.markdown(
        f'<div class="k-card"><span class="k-muted">{sc["title"]}</span><br>'
        f'<span style="font-size:1.8rem"><b>{level}</b></span> · {pct}%<br>{line}</div>',
        unsafe_allow_html=True,
    )
    st.subheader("Senarai semak untuk situasi ini")
    for i, item in enumerate(engine.checklist(sc), 1):
        st.markdown(f"{i}. {item}")
    st.download_button("Simpan senarai semak", engine.checklist_text(sc, data["state"]),
                       file_name=f"kifayah_senarai_semak_{sc['id']}.txt", width="stretch")
    st.divider()
    c1, c2 = st.columns(2)
    c1.button("Cuba situasi lain", type="primary", width="stretch",
              on_click=go, args=("pick",))
    c2.button("Bandingkan 3 situasi", width="stretch", on_click=go, args=("compare",))
    if ss.pre_score is not None and ss.post_score is None:
        st.button("Semak kesediaan semula (selepas)", width="stretch",
                  on_click=go, args=("check",))
    footer()


def screen_compare():
    st.button("← Pilih situasi", on_click=go, args=("pick",))
    st.header("Setiap kes jenazah berbeza")
    st.caption("Perbezaan terbesar berlaku pada jam-jam pertama.")
    st.dataframe(engine.comparison(data), hide_index=True, width="stretch")
    footer()


def screen_sources():
    st.button("← Pilih situasi", on_click=go, args=("pick",))
    st.header("Sumber rujukan")
    st.caption(f"Setiap langkah mesti mempunyai sumber bertulis dan penyemak sebelum disahkan. "
               f"Sumber disemak pada {data.get('sources_checked', '-')}. Keutamaan: JAIS, JAKIM, KKM, "
               "jabatan mufti dan portal rasmi kerajaan; laporan berita hanya sebagai contoh kes.")
    for sid, src in data["sources"].items():
        used = [s["id"] for sc in data["scenarios"] for s in sc["steps"] if sid in s["source_ids"]]
        st.markdown(
            f'<div class="k-card"><b>{src["title"]}</b><br>'
            f'<span class="k-muted">{src["kind"].capitalize()} · {src["publisher"]} · '
            f'digunakan dalam {", ".join(used) or "-"}</span>'
            f'<br>{src["note"]}<br><a href="{src["url"]}" target="_blank">Buka sumber</a></div>',
            unsafe_allow_html=True,
        )
    steps = [s for sc in data["scenarios"] for s in sc["steps"]]
    total = len(steps)
    drafts = sum(1 for s in steps if s["status"] == "draft")
    st.markdown(f"**Status kandungan:** {total - drafts} / {total} langkah disahkan. "
                "Langkah draf ditanda dengan jelas dalam simulasi.")
    footer()


def screen_check():
    after = bool(ss.completed)
    st.button("← Laman utama", on_click=go, args=("home",))
    st.header("Semak Kesediaan" + (" (selepas)" if after else " (sebelum)"))
    st.caption("5 soalan ringkas. Jawapan tidak disimpan di mana-mana.")
    qs = data["readiness_check"]
    with st.form("check"):
        picks = [st.radio(f"{i}. {q['q']}", q["options"], index=None, key=f"rc_{after}_{i}")
                 for i, q in enumerate(qs, 1)]
        submitted = st.form_submit_button("Hantar", type="primary")
    if submitted:
        score = sum(1 for p, q in zip(picks, qs) if p == q["options"][q["answer"]])
        if after:
            ss.post_score = score
        else:
            ss.pre_score = score
        st.success(f"Skor anda: {score} / {len(qs)}")
    if ss.pre_score is not None:
        msg = f"Sebelum: {ss.pre_score} / {len(qs)}"
        if ss.post_score is not None:
            msg += f" · Selepas: {ss.post_score} / {len(qs)}"
        st.markdown(f'<div class="k-card">{msg}</div>', unsafe_allow_html=True)
        if ss.post_score is None:
            st.button("Mula simulasi", type="primary", on_click=go, args=("pick",))
    footer()


SCREENS = {
    "home": screen_home,
    "pick": screen_pick,
    "step": screen_step,
    "feedback": screen_feedback,
    "result": screen_result,
    "compare": screen_compare,
    "sources": screen_sources,
    "check": screen_check,
}
SCREENS[ss.screen]()
