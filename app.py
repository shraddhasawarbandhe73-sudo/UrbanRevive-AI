import json
import streamlit as st

from src.scoring import score_scenario, rank_scenarios
from src.scenarios import build_scenarios
from src.validation import verification_flags
from src.report import build_report
from src.database import create_database, save_asset, get_assets, delete_asset, update_asset

st.set_page_config(
    page_title="UrbanRevive AI",
    page_icon="🏙️",
    layout="wide"
)

create_database()

st.title("🏙️ UrbanRevive AI")

st.subheader(
    "AI-Assisted Decision Support for Reusing Public Assets"
)

st.write(
    "Evaluate underutilized public assets and explore "
    "possible reuse opportunities."
)

st.info(
    "Prototype version: All scores and suggestions require "
    "human verification."
)

# SAVED ASSETS
st.header("Saved Assets")

saved_assets = get_assets()

if saved_assets:
    st.dataframe(saved_assets)
else:
    st.info("No saved assets yet.")

# DELETE ASSET
st.header("Delete Asset")

if saved_assets:
    asset_options = {
        f"{asset[1]} - {asset[2]} (ID: {asset[0]})": asset[0]
        for asset in saved_assets
    }

    selected_asset = st.selectbox(
        "Select Asset to Delete",
        list(asset_options.keys()),
        key="delete_asset_select"
    )

    if st.button("Delete Selected Asset"):
        delete_asset(asset_options[selected_asset])
        st.success("Asset deleted successfully!")
        st.rerun()
else:
    st.info("No assets available to delete.")

# EDIT ASSET
st.header("Edit Asset")

saved_assets_for_edit = get_assets()

if saved_assets_for_edit:

    edit_options = {
        f"{asset[1]} - {asset[2]} (ID: {asset[0]})": asset
        for asset in saved_assets_for_edit
    }

    selected_edit = st.selectbox(
        "Select Asset to Edit",
        list(edit_options.keys()),
        key="edit_asset_select"
    )

    selected_record = edit_options[selected_edit]

    new_name = st.text_input(
        "Updated Asset Name",
        value=selected_record[1],
        key="updated_asset_name"
    )

    new_location = st.text_input(
        "Updated Location",
        value=selected_record[2],
        key="updated_asset_location"
    )

    conditions = ["Good", "Needs repair", "Needs inspection"]

    new_condition = st.selectbox(
        "Updated Condition",
        conditions,
        index=conditions.index(selected_record[3])
        if selected_record[3] in conditions else 0,
        key="updated_condition"
    )

    statuses = ["Yes", "No"]

    new_status = st.selectbox(
        "Updated Underutilized Status",
        statuses,
        index=statuses.index(selected_record[4])
        if selected_record[4] in statuses else 0,
        key="updated_status"
    )

    if st.button("Update Asset Information"):
        st.write("Update button clicked!")
        
        if new_name.strip() and new_location.strip():
            update_asset(
                selected_record[0],
                new_name.strip(),
                new_location.strip(),
                new_condition,
                new_status
            )
            st.success("Asset updated successfully!")
            st.rerun()

        else:
            st.warning("Please enter asset name and location.")
            
else:
    st.info("No assets available to edit.")
st.header("1. Asset Information")

asset_name = st.text_input("Enter Asset Name")
location = st.text_input("Enter Asset Location")
condition = st.selectbox(
    "Asset Condition",
    ["Good", "Needs repair", "Needs inspection"]
)

status = st.selectbox(
    "Underutilized Status",
    ["Yes", "No"]
)

if st.button("Save Asset Information"):
    if asset_name.strip() and location.strip():
        save_asset(asset_name, location, condition, status)
        st.success("Asset information saved successfully!")
    else:
        st.warning("Please enter asset name and location.")

if asset_name and location:

    st.header("2. Reuse Scenario Evaluation")

    scenarios = build_scenarios(asset_name, location)

    evaluated_scenarios = []

    for index, scenario in enumerate(scenarios):

        with st.expander(scenario["name"], expanded=True):

            st.write(scenario["description"])

            scores = {}

            scores["public_need"] = st.slider(
                "Public Need", 0, 100, 50,
                key=f"need_{index}"
            )

            scores["feasibility"] = st.slider(
                "Feasibility", 0, 100, 50,
                key=f"feasibility_{index}"
            )

            scores["social_impact"] = st.slider(
                "Social Impact", 0, 100, 50,
                key=f"impact_{index}"
            )

            scores["renovation_cost"] = st.slider(
                "Renovation Cost Affordability", 0, 100, 50,
                key=f"cost_{index}"
            )

            scores["accessibility"] = st.slider(
                "Accessibility", 0, 100, 50,
                key=f"access_{index}"
            )

            scores["safety_legal"] = st.slider(
                "Safety & Legal Compatibility", 0, 100, 50,
                key=f"safety_{index}"
            )

            scenario["scores"] = scores
            evaluated_scenarios.append(scenario)

    st.header("3. Verification")

    asset_data = {
        "structural_safety": st.checkbox("Structural Safety Verified"),
        "legal_permission": st.checkbox("Legal Permission Verified"),
        "land_use_permission": st.checkbox("Land Use Permission Verified"),
        "cost_estimate": st.checkbox("Cost Estimate Available"),
        "public_need_assessment": st.checkbox("Public Need Assessed"),
    }

    if st.button("Calculate Best Use Score"):

        ranked = rank_scenarios(evaluated_scenarios)

        flags = verification_flags(asset_data)

        st.header("4. Ranked Reuse Recommendations")

        for position, scenario in enumerate(ranked, start=1):

            st.subheader(f"{position}. {scenario['name']}")

            st.write(scenario["description"])

            st.metric(
                "Best Use Score",
                f"{scenario['total_score']}/100"
            )

        st.header("5. Verification Results")

        for flag in flags:

            if flag["status"] == "Verified":
                st.success(f"{flag['check']}: Verified")
            else:
                st.warning(
                    f"{flag['check']}: Verification Required"
                )

        report = build_report(
            asset_name,
            location,
            ranked,
            flags
        )

        st.download_button(
            "Download Evaluation Report",
            data=json.dumps(report, indent=4),
            file_name="urbanrevive_report.json",
            mime="application/json"
        )

        st.caption(
            "This prototype does not provide official "
            "structural, legal or financial approval."
        )

else:
    st.info("Please enter the asset name and location to begin.")