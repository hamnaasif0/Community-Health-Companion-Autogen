import json
from typing import Annotated, List

def match_symptoms(
    user_symptoms: Annotated[List[str], "List of symptoms provided by the user"]
) -> str:
    try:
        with open("data/symptoms_db.json", encoding="utf-8") as f:
            symptoms_data = json.load(f)
    except FileNotFoundError:
        return "Symptoms database not found."
    except json.JSONDecodeError:
        return "Symptoms database is not a valid JSON."

    matched = []
    for s in user_symptoms:
        normalized = s.lower().strip()
        for key in symptoms_data:
            if all(sym.lower().strip() in key.lower() for sym in normalized.split(',')):
                matched.append({
                    "symptom": key,
                    "related_conditions": symptoms_data[key]  # Directly assign list
                })
                break

    if not matched:
        return "No matches found for the given symptoms."

    return json.dumps(matched, indent=2)
