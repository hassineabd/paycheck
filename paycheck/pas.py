"""Prelevement a la source (PAS).

Two modes:
- taux neutre: brackets based on net imposable (default if no rate given)
- taux personnalise: rate provided by employee from impots.gouv.fr
- taux individualise: for couples, computed per individual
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


def amount(net_imposable_monthly, taux_personnalise=None, year=2021):
    rate = taux_personnalise if taux_personnalise is not None else taux_neutre(net_imposable_monthly, year)
    return round(net_imposable_monthly * rate, 2)
