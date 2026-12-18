# Kifayah

**Bersedia sebelum ia berlaku.** Kifayah is a calm, branching simulation that prepares young Malaysian Muslims for the first 24 hours after a family death, so they are not completely dependent on the kariah or the hospital.

Built for **Track 2: Islamic Technology & Gamified Learning**, The Confident Muslim hackathon, Sunway University, 19 December 2026. Team: Ain, Jiah, Nureen, Sofea.

## Problem

Many young Malaysian Muslims do not know who to call first, where to report a death, which documents are needed, or why the process changes between a natural death, an infectious-disease death and a fire death. Confusion in the first hours causes delays, wasted trips and stress for a grieving family.

## User

A young Malaysian Muslim adult (about 20 to 35) who will probably become the family's point person and has never handled a death. They use Kifayah *before* a death happens, while calm and able to learn.

## How it works

1. Pick a situation (Selangor): **A** natural death at home, **B** death from an infectious disease in hospital (COVID-19 as the worked example), **C** fire death, body rentung.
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

**Content status (sources checked 19 Dec 2026):** every step now cites a written source with a link. All steps stay `draft` until an ustaz, JAIS officer or khairat kematian committee signs off as reviewer.

| Source | Publisher | Used for |
| --- | --- | --- |
| [Mengurus kematian](https://www.malaysia.gov.my/my/categories/kematian-pusaka/mengurus-kematian) | MyGOV (official government portal) | A: 999, police burial permit, JPN documents, contact mosque |
| [JAIS statement on hastening burial](https://bernama.com/radio/news.php?id=2573848) | JAIS via Bernama, Jun 2026 | A, C: burial must be hastened; burial application form |
| [GP Pengurusan Jenazah Orang Islam COVID-19](https://www.islam.gov.my/images/ePenerbitan/GP-PENGURUSAN-JENAZAH-ISLAM-COVID-19.pdf) | JAKIM, KKM, PMWP, JAWI (2020) | B: hospital role, tayammum, solat, burial |
| [Handling the deceased of COVID-19](https://covid-19.moh.gov.my/semasa-kkm/122020/handling-the-deceased-of-covid-19-for-muslim-and-non-muslim-patients) | KKM | B: tayammum over outer bag, sealed bag not opened |
| [Fatwa Bil. 21 Pengurusan Jenazah COVID-19](https://mufti.perak.gov.my/images/Fatwa%20tidak%20warta/21%20HUKUM%20DAN%20KAEDAH%20PENGURUSAN%20JENAZAH%20COVID-19.pdf) | Perak Fatwa Committee (2022) | B: mandi is the default; tayammum only when forensic risk assessment says so |
| [Etika Bedah Siasat Menurut Islam](https://appshoshas.moh.gov.my/portal/images/pdf/panduan%20harian%20pdf%20hmi/Etika%20Bedah%20Siasat%20Menurut%20Islam.pdf) | KKM with JAKIM (2017) | C: fire deaths need post-mortem |
| [Bayan Linnas 115: Fiqh Jenazah Kebakaran](https://www.muftiwp.gov.my/ms/artikel/bayan-linnas/665-bayan-linnas-siri-ke-115-fiqh-mati-kebakaran) | Federal Territory Mufti (PMWP) | A, C: mandi is the default; tayammum for severe burns |
| [Irsyad Al-Fatwa 473](https://muftiwp.gov.my/en/artikel/irsyad-fatwa/irsyad-fatwa-umum-cat/4384-irsyad-al-fatwa-series-473-are-those-who-dies-due-to-the-covid-19-pandemic-considered-as-martyrs) | PMWP | Awareness card: syahid akhirat still washed and prayed over |
| [Bayan Linnas 170](https://www.muftiwp.gov.my/ms/artikel/bayan-linnas/3180-bayan-linnas-siri-ke-170-anggota-tisu-dan-janin-orang-islam-hukum-pelupusannya) | PMWP | Awareness card: miscarriage |
| [Jenazah lima beranak rentung dituntut keluarga](https://www.utusan.com.my/nasional/2025/02/jenazah-lima-beranak-rentung-dituntut-keluarga/) | Utusan Malaysia (news, case example only) | C: DNA identification, claiming at forensic unit |

C3 and C5 (DNA identification and where to claim the body) rest on a reported case, not an official procedure; replace with a PDRM or KKM forensic source when found.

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
