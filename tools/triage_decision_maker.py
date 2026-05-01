from typing import Annotated, Union
import json

def triage_decision(
    input_data: Annotated[dict, "Includes symptoms, condition, urgency"]
) -> str:
    try:
        with open("data/triage_rules.json", encoding="utf-8") as f:
            data = json.load(f)
            rules = data["rules"]
    except (FileNotFoundError, json.JSONDecodeError, KeyError):
        return "Error loading triage rules."

    # Extract symptom list
    symptoms_list = input_data.get("symptoms", [])
    summary = " ".join(symptoms_list).lower()

    for rule in rules:
        if "if_contains" in rule:
            if all(symptom.lower() in summary for symptom in rule["if_contains"]):
                return f"{rule['action']} — {rule['reason']}"

    for rule in rules:
        if rule.get("default"):
            return f"{rule['action']} — {rule['reason']}"

    return "No recommendation found."
