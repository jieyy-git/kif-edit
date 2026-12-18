# Tech

- Streamlit front end (`app.py`), pure-Python engine (`engine.py`, no Streamlit imports).
- Content: one JSON file per state in `data/`. No database, no accounts, no personal data.
- Tests: `pytest` in `tests/`. Validator CLI: `python engine.py` (exit 1 on rule errors).
- Hosting: Streamlit Community Cloud from the public GitHub repo; must work on a phone with no login.
