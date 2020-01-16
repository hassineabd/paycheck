"""Salary calculator -- brut to net."""

from paycheck.tax_brackets import load

GLOBAL_COTISATION_RATE = 0.22


def brut_to_net(brut_monthly):
    return round(brut_monthly * (1 - GLOBAL_COTISATION_RATE), 2)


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
