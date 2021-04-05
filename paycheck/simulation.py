"""Run multiple scenarios at once and return a comparison table."""
from paycheck.cli import to_dict


def run(scenarios, year=2021):
    """scenarios: list of dicts {brut, cadre, label}."""
    rows = []
    for s in scenarios:
        d = to_dict(s["brut"], s.get("cadre", False), year)
        rows.append({
            "label": s.get("label", "scenario"),
            "brut": d["brut"],
            "net": d["net"],
            "total_cot": d["total"],
        })
    return rows
