from src.scenarios import build_scenarios


def test_build_scenarios():

    scenarios = build_scenarios(
        "Old Government Building",
        "Nagpur"
    )

    assert len(scenarios) == 3

    assert scenarios[0]["name"] == "Community Centre"

    assert scenarios[0]["asset"] == "Old Government Building"

    assert scenarios[0]["location"] == "Nagpur"