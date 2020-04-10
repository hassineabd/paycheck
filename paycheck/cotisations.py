"""Cotisations sociales (employee side) - registry pattern."""

PMSS_2020 = 3428


class Cotisation:
    def __init__(self, name, rate, assiette_func=None, deductible=False):
        self.name = name
        self.rate = rate
        self.assiette_func = assiette_func or (lambda brut: brut)
        self.deductible = deductible

    def amount(self, brut):
        return round(self.assiette_func(brut) * self.rate, 2)


def _assiette_csg(brut):
    return brut * 0.9825


def _capped_pmss(brut):
    return min(brut, PMSS_2020)


def _t2_pmss(brut):
    return max(0, min(brut, 8 * PMSS_2020) - PMSS_2020)


REGISTRY = [
    Cotisation("CSG deductible",     0.068, _assiette_csg, deductible=True),
    Cotisation("CSG non-deductible", 0.024, _assiette_csg),
    Cotisation("CRDS",               0.005, _assiette_csg),
    Cotisation("Vieillesse plafonnee",   0.069, _capped_pmss),
    Cotisation("Vieillesse deplafonnee", 0.004),
    Cotisation("ARRCO T1",           0.0315, _capped_pmss),
    Cotisation("ARRCO T2",           0.0865, _t2_pmss),
    Cotisation("CEG T1",             0.0086, _capped_pmss),
    Cotisation("CEG T2",             0.0108, _t2_pmss),
]


def total(brut):
    return round(sum(c.amount(brut) for c in REGISTRY), 2)


def deductible_total(brut):
    return round(sum(c.amount(brut) for c in REGISTRY if c.deductible), 2)


# Retraite cadre additional layers (only if cadre)
# AGIRC-ARRCO T1 already in main registry; cadre adds T2 cadre + APEC
APEC_RATE = 0.00024  # 0.024% on T1+T2
CADRE_T2_EXTRA = 0.0  # placeholder


def cadre_extras(brut):
    """Returns list of (name, amount) for cadre-specific cotisations."""
    apec = round(min(brut, 4 * PMSS_2020) * APEC_RATE, 2)
    return [
        ("APEC", apec),
    ]


# CEG (formerly AGFF) - retraite complementaire layer
CEG_T1_RATE = 0.0086
CEG_T2_RATE = 0.0108


def ceg_t1(brut):
    return round(min(brut, PMSS_2020) * CEG_T1_RATE, 2)


def ceg_t2(brut):
    return round(max(0, min(brut, 8 * PMSS_2020) - PMSS_2020) * CEG_T2_RATE, 2)


# Tickets restaurant: deducted from brut imposable
# - employer pays at most 5.55 EUR/day in 2020, capped at 50% of total ticket
# - employee pays the rest, NOT deductible from imposable
TICKET_RESTO_VALUE_2020 = 8.50  # typical
TICKET_RESTO_EMPLOYER_MAX = 5.55


def tickets_resto_employer(num_days, ticket_value=TICKET_RESTO_VALUE_2020):
    employer = min(ticket_value * 0.5, TICKET_RESTO_EMPLOYER_MAX)
    return round(employer * num_days, 2)


def tickets_resto_employee(num_days, ticket_value=TICKET_RESTO_VALUE_2020):
    employer = tickets_resto_employer(num_days, ticket_value)
    total = ticket_value * num_days
    return round(total - employer, 2)


# Mutuelle santé: employer/employee share. Default 50/50.
MUTUELLE_DEFAULT_MONTHLY = 60.0


def mutuelle_employee(monthly_total=MUTUELLE_DEFAULT_MONTHLY, employer_share=0.5):
    return round(monthly_total * (1 - employer_share), 2)


# Prevoyance (incapacite, deces, invalidite) -- usually only cadres
PREVOYANCE_T1_RATE_CADRE = 0.0150
PREVOYANCE_T2_RATE_CADRE = 0.0150


def prevoyance(brut, is_cadre):
    if not is_cadre:
        return 0.0
    t1 = min(brut, PMSS_2020) * PREVOYANCE_T1_RATE_CADRE
    t2 = max(0, min(brut, 4 * PMSS_2020) - PMSS_2020) * PREVOYANCE_T2_RATE_CADRE
    return round(t1 + t2, 2)
