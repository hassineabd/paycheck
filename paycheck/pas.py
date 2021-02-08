"""Prelevement a la source (PAS).

Two modes:
- taux neutre: brackets based on net imposable
- taux personnalise: rate provided by employee (from impots.gouv.fr)
"""


# Taux neutre 2021 (simplified -- monthly net imposable brackets)
TAUX_NEUTRE_2021 = [
    (1418, 0.0),
    (1473, 0.005),
    (1567, 0.013),
    (1673, 0.021),
    (1787, 0.029),
    (1883, 0.035),
    (2008, 0.041),
    (2376, 0.054),
    (2720, 0.075),
    (3098, 0.099),
    (3624, 0.123),
    (4338, 0.165),
    (5560, 0.197),
]


def taux_neutre(net_imposable_monthly, year=2021):
    if year != 2021:
        raise NotImplementedError("only 2021 taux neutre is shipped")
    for threshold, rate in TAUX_NEUTRE_2021:
        if net_imposable_monthly <= threshold:
            return rate
    return 0.20  # simplified upper rate
