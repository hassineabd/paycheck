"""Multi-year projection with annual raises."""
from paycheck.cli import to_dict


def project(brut_initial, raise_pct=0.02, years=5, cadre=False):
    """Returns list of {year, brut, net} over N years given a yearly raise."""
    brut = brut_initial
    out = []
    for i in range(years):
        d = to_dict(brut, cadre)
        out.append({
            "year": i + 1,
            "brut_monthly": brut,
            "net_monthly": d["net"],
            "net_yearly": round(d["net"] * 12, 2),
        })
        brut = round(brut * (1 + raise_pct), 2)
    return out
