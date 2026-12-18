import copy

import engine


def data():
    return engine.load_state("selangor")


def test_content_rules_pass():
    errors, _ = engine.validate(data())
    assert errors == [], "\n".join(errors)


def test_three_scenarios_with_5_to_7_steps():
    d = data()
    assert [s["id"] for s in d["scenarios"]] == ["A", "B", "C"]
    for sc in d["scenarios"]:
        assert 5 <= len(sc["steps"]) <= 7


def test_verified_step_without_source_is_rejected():
    d = copy.deepcopy(data())
    step = d["scenarios"][1]["steps"][0]
    step["status"] = "verified"
    step["reviewer"] = "Ustaz Contoh"
    step["source_ids"] = []
    errors, _ = engine.validate(d)
    assert any("verified step has no source" in e for e in errors)


def test_verified_step_without_reviewer_is_rejected():
    d = copy.deepcopy(data())
    d["scenarios"][1]["steps"][0]["status"] = "verified"
    errors, _ = engine.validate(d)
    assert any("no reviewer" in e for e in errors)


def test_unknown_source_is_rejected():
    d = copy.deepcopy(data())
    d["scenarios"][1]["steps"][0]["source_ids"] = ["does-not-exist"]
    errors, _ = engine.validate(d)
    assert any("unknown source" in e for e in errors)


def test_readiness_levels():
    sc = engine.get_scenario(data(), "B")
    n = len(sc["steps"])
    assert engine.readiness(["tepat"] * n, sc)[1] == "Bersedia"
    assert engine.readiness(["silap"] * n, sc)[1] == "Perlu Belajar Lagi"
    assert engine.readiness(["kurang_tepat"] * n, sc)[1] == "Hampir Bersedia"


def test_shuffle_is_stable():
    step = data()["scenarios"][0]["steps"][0]
    assert engine.shuffled_choices(step) == engine.shuffled_choices(step)


def test_checklist_and_comparison():
    d = data()
    sc = engine.get_scenario(d, "C")
    assert len(engine.checklist(sc)) == len(sc["steps"])
    rows = engine.comparison(d)
    assert len(rows) == 5 and all(len(r) == 4 for r in rows)


def test_every_step_and_card_has_a_source_with_url():
    d = data()
    for sc in d["scenarios"]:
        for step in sc["steps"]:
            assert step["source_ids"], f"{step['id']} has no source"
    for card in d["awareness_cards"]:
        assert card["source_ids"], f"card {card['id']} has no source"
    for sid, src in d["sources"].items():
        assert src["url"].startswith("https://"), f"source {sid} has no URL"
