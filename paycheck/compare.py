"""Compare two brut scenarios side by side."""
from paycheck.cli import to_dict


def diff(brut_a, brut_b, cadre=False):
    a = to_dict(brut_a, cadre)
    b = to_dict(brut_b, cadre)
    return {
        "a": {"brut": a["brut"], "net": a["net"]},
        "b": {"brut": b["brut"], "net": b["net"]},
        "delta_brut": round(b["brut"] - a["brut"], 2),
        "delta_net":  round(b["net"]  - a["net"], 2),
    }
