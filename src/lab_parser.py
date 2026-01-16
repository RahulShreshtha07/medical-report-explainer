import re
import pandas as pd

# Educational fallback ranges (Indian reference values)
INDIAN_LAB_RANGES = {
    "hemoglobin_male": (13.0, 17.0, "g/dL"),
    "hemoglobin_female": (12.0, 15.0, "g/dL"),
    "wbc": (4000, 11000, "cells/uL"),
    "platelets": (150000, 450000, "cells/uL"),
}


def parse_lab_values(text: str, gender: str = "male") -> pd.DataFrame:
    """
    Parse common lab values from extracted PDF text and flag abnormalities.
    Educational use only. Not medical advice.
    """
    results = []

    patterns = {
        "hemoglobin": r"(hemoglobin|hb)\s*[:\-]?\s*(\d+\.?\d*)",
        "wbc": r"(wbc|white blood cell)\s*[:\-]?\s*(\d+)",
        "platelets": r"(platelet count|platelets)\s*[:\-]?\s*(\d+)",
    }

    for test, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if not match:
            continue

        value = float(match.group(2))

        if test == "hemoglobin":
            low, high, unit = INDIAN_LAB_RANGES[f"hemoglobin_{gender.lower()}"]
        else:
            low, high, unit = INDIAN_LAB_RANGES[test]

        if value < low:
            status = "Low"
        elif value > high:
            status = "High"
        else:
            status = "Normal"

        results.append({
            "Test": test.capitalize(),
            "Value": value,
            "Unit": unit,
            "Reference Range": f"{low}–{high}",
            "Status": status
        })

    return pd.DataFrame(results)
