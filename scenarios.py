def build_scenarios(asset_name, location):

    scenarios = [
        {
            "name": "Community Centre",
            "description": (
                "Reuse the asset as a community space for "
                "local meetings, learning and public activities."
            ),
            "asset": asset_name,
            "location": location,
        },
        {
            "name": "Skill Development Centre",
            "description": (
                "Reuse the asset for skill training, workshops "
                "and employment-oriented learning."
            ),
            "asset": asset_name,
            "location": location,
        },
        {
            "name": "Public Service Centre",
            "description": (
                "Reuse the asset to provide useful public "
                "services and citizen support facilities."
            ),
            "asset": asset_name,
            "location": location,
        },
    ]

    return scenarios