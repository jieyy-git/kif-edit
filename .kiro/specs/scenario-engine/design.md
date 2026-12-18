# Design: scenario engine

- `engine.py`: `load_state`, `validate` (errors, warnings), `score_choice`, `readiness`, `shuffled_choices` (seeded by step id), `checklist`, `checklist_text`, `comparison`, `get_scenario`. CLI `python engine.py` exits 1 on errors.
- `app.py`: screens chosen by `st.session_state.screen`: home, pick, step, feedback, result, compare, sources, check.
- Session state: `scenario_id`, `step_index`, `answers`, `last_choice`, `completed`, `pre_score`, `post_score`.
- Data: `data/scenarios_<state>.json` with `sources`, `scenarios[].steps[]`, `compare`, `awareness_cards`, `readiness_check`.
