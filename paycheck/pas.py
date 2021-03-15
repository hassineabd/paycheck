"""Prelevement a la source (PAS).

Modes:
- taux_neutre: brackets based on net imposable (default)
- taux_personnalise: rate provided by employee (from impots.gouv.fr)
- taux_individualise: for couples, computed per individual based on respective revenue
"""


TAUX_NEUTRE_2021 = [
    (1418, 0.0), (1473, 0.005), (1567, 0.013), (1673, 0.021),
    (1787, 0.029), (1883, 0.035), (2008, 0.041), (2376, 0.054),
    (2720, 0.075), (3098, 0.099), (3624, 0.123), (4338, 0.165),
    (5560, 0.197),
]


def taux_neutre(net_imposable_monthly, year=2021):
    if year != 2021:
        raise NotImplementedError("only 2021 taux neutre shipped")
    for threshold, rate in TAUX_NEUTRE_2021:
        if net_imposable_monthly <= threshold:
            return rate
    return 0.20


def taux_individualise(brut_a, brut_b, taux_foyer):
    """Approximation: rate prorated by brut share, capped to 2x for big gaps."""
    total = brut_a + brut_b
    if total <= 0:
        return taux_foyer, taux_foyer
    share_a = brut_a / total
    share_b = brut_b / total
    # individualisation increases the gap: high earner gets above-average rate,
    # low earner gets below. A simple model: rate * 2 * share, capped.
    rate_a = min(1.0, taux_foyer * 2 * share_a)
    rate_b = min(1.0, taux_foyer * 2 * share_b)
    return rate_a, rate_b


def amount(net_imposable_monthly, taux_personnalise=None, year=2021):
    rate = taux_personnalise if taux_personnalise is not None else taux_neutre(net_imposable_monthly, year)
    return round(net_imposable_monthly * rate, 2)
