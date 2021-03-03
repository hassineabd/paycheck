"""Yearly summary: aggregate over 12 months."""
from paycheck.cli import to_dict


def yearly(brut_monthly, cadre=False, year=2021):
    d = to_dict(brut_monthly, cadre, year)
    return {
        "year": year,
        "brut_yearly":  round(d["brut"]  * 12, 2),
        "net_yearly":   round(d["net"]   * 12, 2),
        "total_cot_yearly": round(d["total"] * 12, 2),
    }
