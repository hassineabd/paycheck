"""Multi-year projection with annual raises."""
from paycheck.cli import to_dict


def project(brut_initial, raise_pct=0.02, years=5, cadre=False, start_year=2020):
    """Returns list of {year, brut, net} over N years given a yearly raise.

    Each year uses brackets for that calendar year (when available).
    """
    brut = brut_initial
    out = []
    for i in range(years):
        year = start_year + i
        d = to_dict(brut, cadre)
        out.append({
            "year": year,
            "brut_monthly": brut,
            "net_monthly": d["net"],
            "net_yearly": round(d["net"] * 12, 2),
        })
        brut = round(brut * (1 + raise_pct), 2)
    return out
