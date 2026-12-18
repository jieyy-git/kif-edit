"""Kifayah scenario engine.

Pure Python, no Streamlit imports, so it can be unit-tested and checked by the
Kiro hook. The engine never creates religious or procedural content: it only
loads, validates, scores and arranges what is in data/scenarios_<state>.json.
"""

from __future__ import annotations

import json
import random
from pathlib import Path

CHOICE_TYPES = ("tepat", "kurang_tepat", "silap")
POINTS = {"tepat": 2, "kurang_tepat": 1, "silap": 0}
STATUSES = ("draft", "verified")

LEVELS = [
    (80, "Bersedia", "Anda mampu membimbing keluarga melalui situasi ini."),
    (50, "Hampir Bersedia", "Semak senarai semak sekali lagi."),
    (0, "Perlu Belajar Lagi", "Cuba sekali lagi. Setiap percubaan membina kesediaan."),
]

COMPARE_ROWS = [
    ("who_first", "Siapa mengambil alih dahulu"),
    ("reporting", "Laporan dan pelepasan"),
    ("identification", "Pengecaman"),
    ("mandi", "Mandi jenazah"),
    ("family_can", "Apa keluarga boleh dan tidak boleh buat"),
]

DATA_DIR = Path(__file__).parent / "data"


def load_state(state: str = "selangor") -> dict:
    """Load the scenario file for one state."""
    path = DATA_DIR / f"scenarios_{state.lower()}.json"
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def validate(data: dict) -> tuple[list[str], list[str]]:
    """Check the content rules.

    Returns (errors, warnings). Errors break the rules in
    .kiro/steering/content-rules.md and fail the tests. Warnings mark draft
    content that still needs a source or a reviewer before launch.
    """
    errors: list[str] = []
    warnings: list[str] = []
    sources = data.get("sources", {})
    seen_ids: set[str] = set()

    for scenario in data.get("scenarios", []):
        sid = scenario.get("id", "?")
        steps = scenario.get("steps", [])
        if not steps:
            errors.append(f"{sid}: scenario has no steps")
        for step in steps:
            where = f"{sid}/{step.get('id', '?')}"
            if step.get("id") in seen_ids:
                errors.append(f"{where}: duplicate step id")
            seen_ids.add(step.get("id"))

            for key in ("question", "choices", "feedback", "correct_step",
                        "checklist_item", "status", "source_ids", "reviewer"):
                if key not in step:
                    errors.append(f"{where}: missing field '{key}'")

            choices = step.get("choices", [])
            types = sorted(c.get("type") for c in choices)
            if len(choices) != 3 or types != sorted(CHOICE_TYPES):
                errors.append(f"{where}: needs exactly 3 choices, one of each type")
            for t in CHOICE_TYPES:
                if not step.get("feedback", {}).get(t):
                    errors.append(f"{where}: missing feedback for '{t}'")

            status = step.get("status")
            if status not in STATUSES:
                errors.append(f"{where}: status must be 'draft' or 'verified'")

            src = step.get("source_ids", [])
            for s in src:
                if s not in sources:
                    errors.append(f"{where}: unknown source id '{s}'")

            if status == "verified":
                if not src:
                    errors.append(f"{where}: verified step has no source")
                if not step.get("reviewer"):
                    errors.append(f"{where}: verified step has no reviewer")
            elif status == "draft":
                if not src:
                    warnings.append(f"{where}: draft, no source yet")
                else:
                    warnings.append(f"{where}: draft, awaiting reviewer")

    for card in data.get("awareness_cards", []):
        where = f"card/{card.get('id', '?')}"
        if not card.get("source_ids"):
            errors.append(f"{where}: awareness card has no source")
        for s in card.get("source_ids", []):
            if s not in sources:
                errors.append(f"{where}: unknown source id '{s}'")

    for sid, src in sources.items():
        if not src.get("url"):
            warnings.append(f"source/{sid}: no URL")

    return errors, warnings


def score_choice(choice_type: str) -> int:
    return POINTS[choice_type]


def max_points(scenario: dict) -> int:
    return len(scenario["steps"]) * POINTS["tepat"]


def readiness(answer_types: list[str], scenario: dict) -> tuple[int, str, str]:
    """Return (percent, level name, closing line) for one run."""
    total = sum(score_choice(t) for t in answer_types)
    pct = round(100 * total / max_points(scenario)) if scenario["steps"] else 0
    for threshold, name, line in LEVELS:
        if pct >= threshold:
            return pct, name, line
    return pct, LEVELS[-1][1], LEVELS[-1][2]


def shuffled_choices(step: dict) -> list[dict]:
    """Choices in a fixed shuffled order per step, so reruns do not reorder them."""
    choices = list(step["choices"])
    random.Random(step["id"]).shuffle(choices)
    return choices


def checklist(scenario: dict) -> list[str]:
    return [s["checklist_item"] for s in scenario["steps"]]


def checklist_text(scenario: dict, state: str) -> str:
    lines = [f"Kifayah - Senarai semak: {scenario['title']} ({state})", ""]
    for i, item in enumerate(checklist(scenario), 1):
        lines.append(f"{i}. {item}")
    lines += ["", "Rujuk pegawai agama untuk kes khas."]
    return "\n".join(lines)


def comparison(data: dict) -> list[dict]:
    rows = []
    for key, label in COMPARE_ROWS:
        row = {"Perkara": label}
        for sc in data["scenarios"]:
            row[sc["short"]] = sc.get("compare", {}).get(key, "-")
        rows.append(row)
    return rows


def get_scenario(data: dict, scenario_id: str) -> dict:
    for sc in data["scenarios"]:
        if sc["id"] == scenario_id:
            return sc
    raise KeyError(scenario_id)


if __name__ == "__main__":
    # Used by the Kiro on-save hook: prints problems, exits 1 on errors.
    import sys

    errs, warns = validate(load_state())
    for w in warns:
        print("WARN ", w)
    for e in errs:
        print("ERROR", e)
    print(f"{len(errs)} error(s), {len(warns)} warning(s)")
    sys.exit(1 if errs else 0)
