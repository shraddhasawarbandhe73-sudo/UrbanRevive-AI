from src.scoring import score_scenario


def test_score_scenario():

    scores = {
        "public_need": 90,
        "feasibility": 80,
        "social_impact": 85,
        "renovation_cost": 70,
        "accessibility": 90,
        "safety_legal": 80,
    }

    result = score_scenario(scores)

    assert result == 83


def test_score_is_zero():

    scores = {
        "public_need": 0,
        "feasibility": 0,
        "social_impact": 0,
        "renovation_cost": 0,
        "accessibility": 0,
        "safety_legal": 0,
    }

    assert score_scenario(scores) == 0