"""Salary calculator -- brut to net."""

from paycheck import cotisations
from paycheck.tax_brackets import load


def brut_to_net(brut_monthly):
    return round(brut_monthly - cotisations.total(brut_monthly), 2)


def with_13th_month(brut_monthly, months_worked=12):
    """Brut + prorata 13th month based on months_worked / 12."""
    if months_worked < 0 or months_worked > 12:
        raise ValueError("months_worked must be in [0, 12]")
    return round(brut_monthly + brut_monthly * months_worked / 12 / 12 * 12 / 12, 2)


def ir_yearly(net_imposable_yearly, year=2020):
    brackets = load(year)["ir_brackets"]
    tax = 0.0
    prev = 0.0
    for b in brackets:
        upto = b["upto"]
        rate = b["rate"]
        if upto is None or net_imposable_yearly <= upto:
            tax += (net_imposable_yearly - prev) * rate
            return round(tax, 2)
        tax += (upto - prev) * rate
        prev = upto
    return round(tax, 2)
