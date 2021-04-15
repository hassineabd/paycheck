"""Pure calc functions, no IO."""
from paycheck.cotisations import REGISTRY, cadre_extras


def compute(brut, cadre, year):
    items = [{"name": c.name, "amount": c.amount(brut, year)} for c in REGISTRY]
    if cadre:
        items.extend({"name": n, "amount": a} for n, a in cadre_extras(brut, year))
    total = sum(i["amount"] for i in items)
    return {
        "year": year,
        "brut": brut,
        "cadre": cadre,
        "cotisations": items,
        "total": round(total, 2),
        "net": round(brut - total, 2),
    }
