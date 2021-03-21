"""Prelevement a la source (PAS) - main entry point.

Imports kept light to avoid circular deps with cli.py.
"""


def _load_brackets(year):
    # local import to avoid pulling _pas_brackets when only typing-importing pas
    from paycheck._pas_brackets import TAUX_NEUTRE_2021
    if year != 2021:
        raise NotImplementedError("only 2021 taux neutre shipped")
    return TAUX_NEUTRE_2021


def taux_neutre(net_imposable_monthly, year=2021):
    for threshold, rate in _load_brackets(year):
        if net_imposable_monthly <= threshold:
            return rate
    return 0.20


def taux_individualise(brut_a, brut_b, taux_foyer):
    total = brut_a + brut_b
    if total <= 0:
        return taux_foyer, taux_foyer
    share_a = brut_a / total
    share_b = brut_b / total
    return min(1.0, taux_foyer * 2 * share_a), min(1.0, taux_foyer * 2 * share_b)


def amount(net_imposable_monthly, taux_personnalise=None, year=2021):
    rate = taux_personnalise if taux_personnalise is not None else taux_neutre(net_imposable_monthly, year)
    return round(net_imposable_monthly * rate, 2)
