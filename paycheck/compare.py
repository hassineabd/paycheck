"""Compare two brut scenarios side by side."""
from paycheck.cli import to_dict


def diff(brut_a, brut_b, cadre=False):
    a = to_dict(brut_a, cadre)
    b = to_dict(brut_b, cadre)
    return {
        "a": {"brut": a["brut"], "net": a["net"], "total_cot": a["total"]},
        "b": {"brut": b["brut"], "net": b["net"], "total_cot": b["total"]},
        "delta_brut": round(b["brut"] - a["brut"], 2),
        "delta_net":  round(b["net"]  - a["net"], 2),
        "delta_pct":  round((b["net"] - a["net"]) / a["net"] * 100, 2) if a["net"] else None,
    }


def render(comparison):
    c = comparison
    lines = [
        "{:<10} {:>12} {:>12}".format("", "A", "B"),
        "{:<10} {:>12.2f} {:>12.2f}".format("brut", c["a"]["brut"], c["b"]["brut"]),
        "{:<10} {:>12.2f} {:>12.2f}".format("net",  c["a"]["net"],  c["b"]["net"]),
        "delta brut: {:+.2f} ({:+.2f}% net)".format(c["delta_brut"], c["delta_pct"] or 0),
    ]
    return "\n".join(lines)
