import json
from typing import Annotated
from difflib import get_close_matches

def fetch_condition_info(
    condition_name: Annotated[str, "Name of the medical condition to explain"]
) -> str:
    try:
        with open("data/conditions_info.json", encoding="utf-8") as f:
            conditions = json.load(f)
    except FileNotFoundError:
        return "Condition info file not found."
    except json.JSONDecodeError:
        return "Condition info file is not a valid JSON."

    # Normalize input
    name = condition_name.lower().strip()

    # Try case-insensitive matching
    for key in conditions:
        if key.lower() == name:
            return json.dumps(conditions[key], indent=2)

    # Try case-insensitive fuzzy match
    matches = get_close_matches(name, map(str.lower, conditions.keys()), n=1, cutoff=0.75)
    if matches:
        # Find original key with matching lowercase
        key = next(k for k in conditions if k.lower() == matches[0])
        return json.dumps(conditions[key], indent=2)

    return f"No information available for '{condition_name}'."
