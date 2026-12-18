# Kifayah

**Bersedia sebelum ia berlaku.** Kifayah is a calm, branching simulation that prepares young Malaysian Muslims for the first 24 hours after a family death, so they are not completely dependent on the kariah or the hospital.

Built for **Track 2: Islamic Technology & Gamified Learning**, The Confident Muslim hackathon, Sunway University, 19 December 2026. Team: Ain, Jiah, Nureen, Sofea.

## Problem

Many young Malaysian Muslims do not know who to call first, where to report a death, which documents are needed, or why the process changes between a natural death, an infectious-disease death and a fire death. Confusion in the first hours causes delays, wasted trips and stress for a grieving family.

## User

A young Malaysian Muslim adult (about 20 to 35) who will probably become the family's point person and has never handled a death. They use Kifayah *before* a death happens, while calm and able to learn.

## How it works

1. Pick a situation (Selangor): **A** natural death at home, **B** COVID-19 death in hospital, **C** fire death, body rentung.
2. Make 5 to 6 decisions. Every choice gets immediate feedback: the real-life consequence, the correct step and its source.
3. A wrong choice never ends the run. No lives, no timer, no "Game Over".
4. Finish with a **Tahap Kesediaan** (Bersedia / Hampir Bersedia / Perlu Belajar Lagi) and a checklist you can download.
5. Compare the three paths side by side: every jenazah case is different.
6. Optional 5-question **Semak Kesediaan** before and after play, to measure the change in readiness.

## Why not just ask ChatGPT?

ChatGPT can explain once, but it cannot make you practise, cannot show how the path changes between situations, and may mix state or mazhab rules. Kifayah's content is a fixed, sourced set of scenarios. **No AI generates any ruling.**

## Trust: every step needs a source

- All content lives in `data/scenarios_selangor.json` (one file per state).
- Every step has `source_ids`, `reviewer` and `status` (`draft` or `verified`).
- `engine.validate()` rejects any verified step without a known source or a named reviewer. Draft steps are shown in the app with a visible **Draf** tag.
- Mazhab Syafi'i, as practised in Malaysia. Every screen says "Rujuk pegawai agama untuk kes khas."

**Content status:** all steps are currently `draft` and awaiting review by an ustaz or khairat kematian officer. Scenario B is based on KKM COVID-19 guidance; scenario C draws on an MOH post-mortem guide, a mufti's guidance reported by Bernama and news reports; scenario A's Selangor reporting steps still need an official source (PDRM, JPN or JAIS).

## How we used Kiro

| Kiro feature | In this repo |
| --- | --- |
| Steering | `.kiro/steering/product.md` (one user, one pain point, tone), `content-rules.md` ("never generate religious rulings"), `tech.md` |
| Spec | `.kiro/specs/scenario-engine/` requirements, design and tasks |
| Hook on save | `.kiro/hooks/validate-scenarios.kiro.hook`: every save of `data/scenarios_*.json` runs the validator and tests |
| Manual hook | `.kiro/hooks/spec-readme-check.kiro.hook`: check code against spec, update README |

## Tech stack

- Python, **Streamlit** (front end), pure-Python engine (`engine.py`)
- JSON content files, no database, no accounts, no personal data
- `pytest` tests
- Hosted on Streamlit Community Cloud

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
python engine.py        # content validator (exit 1 on rule errors)
python -m pytest -q     # tests
```

## Project structure

```text
app.py                      screens (home, pick, step, feedback, result, compare, sources, check)
engine.py                   load, validate, score, readiness, checklist, comparison
data/scenarios_selangor.json
tests/test_scenarios.py
.kiro/                      steering, spec, hooks
.streamlit/config.toml      calm theme
```

## Roadmap

1. Selangor content reviewed by JAIS or a mosque khairat kematian committee.
2. More states, starting with those that publish their own guidelines.
3. Update content when JAKIM releases its new national jenazah guideline.
4. Partner with mosques for pengurusan jenazah courses.
5. More situations (miscarriage, drowning, road accidents, death abroad).

*Kifayah is a preparation tool, not a substitute for advice from the religious authorities.*
