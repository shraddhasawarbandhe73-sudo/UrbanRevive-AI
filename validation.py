def verification_flags(asset_data):

    checks = {
        "Structural Safety": asset_data.get("structural_safety", False),
        "Legal Permission": asset_data.get("legal_permission", False),
        "Land Use Permission": asset_data.get("land_use_permission", False),
        "Cost Estimate": asset_data.get("cost_estimate", False),
        "Public Need Assessment": asset_data.get("public_need_assessment", False),
    }

    flags = []

    for check_name, completed in checks.items():
        if completed:
            flags.append({
                "check": check_name,
                "status": "Verified"
            })
        else:
            flags.append({
                "check": check_name,
                "status": "Verification Required"
            })

    return flags