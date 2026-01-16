from typing import List, Dict


def assign_status(value: float, low: float, high: float) -> str:
    if value < low:
        return "❌ Low"
    elif value > high:
        return "⚠️ High"
    else:
        return "✅ Normal"


def build_findings(lab_results: List[Dict]) -> List[Dict]:
    """
    Adds status labels to extracted lab values.
    """
    findings = []
    for lab in lab_results:
        status = assign_status(
            lab["value"],
            lab["ref_low"],
            lab["ref_high"]
        )
        lab["status"] = status
        findings.append(lab)
    return findings


def extract_key_alerts(findings: List[Dict]) -> List[str]:
    """
    Highlight abnormal values only.
    """
    alerts = []
    for f in findings:
        if "⚠️" in f["status"] or "❌" in f["status"]:
            alerts.append(
                f'{f["test"]}: {f["value"]} ({f["status"]})'
            )
    return alerts

def generate_next_steps(alerts: List[str]) -> List[str]:
    if not alerts:
        return ["All results appear within normal ranges."]

    return [
        "Consider discussing these findings with a healthcare professional.",
        "Follow-up tests may be recommended based on clinical guidance.",
        "Lifestyle or monitoring advice may be provided by your doctor."
    ]
def coverage_score(findings_count: int) -> str:
    return f"Explanation based on {findings_count} identified test results"
