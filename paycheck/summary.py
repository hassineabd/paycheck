"""Yearly summary: aggregate over N months."""
from paycheck.cli import to_dict


def yearly(brut_monthly, cadre=False, year=2021, months=12):
    if months < 1 or months > 12:
        raise ValueError("months must be 1..12")
    d = to_dict(brut_monthly, cadre, year)
    return {
        "year": year,
        "months": months,
        "brut_total":  round(d["brut"]  * months, 2),
        "net_total":   round(d["net"]   * months, 2),
        "total_cot":   round(d["total"] * months, 2),
    }
