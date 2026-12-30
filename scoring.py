WEIGHTS = {
    "public_need": 0.25,
    "feasibility": 0.20,
    "social_impact": 0.20,
    "renovation_cost": 0.15,
    "accessibility": 0.10,
    "safety_legal": 0.10
}


def score_scenario(scores):
    total_score = 0

    for criterion, weight in WEIGHTS.items():
        total_score += scores.get(criterion, 0) * weight

    return round(total_score, 2)


def rank_scenarios(scenarios):
    ranked = []

    for scenario in scenarios:
        score = score_scenario(scenario.get("scores", {}))

        ranked.append({
            **scenario,
            "total_score": score
        })

    return sorted(
        ranked,
        key=lambda item: item["total_score"],
        reverse=True
    )