def build_report(asset_name, location, ranked_scenarios, flags):

    report = {
        "asset_name": asset_name,
        "location": location,
        "recommended_scenarios": ranked_scenarios,
        "verification_checks": flags,
        "notice": (
            "This is a prototype decision-support report. "
            "All recommendations require human verification "
            "and official approvals."
        )
    }

    return report