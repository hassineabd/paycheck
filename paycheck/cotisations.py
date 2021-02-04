"""Cotisations sociales (employee side) - registry pattern."""

from paycheck.tax_brackets import load


class Cotisation:
    def __init__(self, name, rate, assiette_func=None, deductible=False):
        self.name = name
        self.rate = rate
        self.assiette_func = assiette_func or (lambda brut, year: brut)
        self.deductible = deductible

    def amount(self, brut, year=2020):
        return round(self.assiette_func(brut, year) * self.rate, 2)


def _pmss(year):
    return load(year)["pmss_monthly"]


def _assiette_csg(brut, year):
    return brut * 0.9825


def _capped_pmss(brut, year):
    return min(brut, _pmss(year))


def _t2_pmss(brut, year):
    return max(0, min(brut, 8 * _pmss(year)) - _pmss(year))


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


APEC_RATE = 0.00024
PREVOYANCE_T1_RATE_CADRE = 0.0150
PREVOYANCE_T2_RATE_CADRE = 0.0150


def cadre_extras(brut, year=2020):
    pmss = _pmss(year)
    apec = round(min(brut, 4 * pmss) * APEC_RATE, 2)
    prev_t1 = round(min(brut, pmss) * PREVOYANCE_T1_RATE_CADRE, 2)
    prev_t2 = round(max(0, min(brut, 4 * pmss) - pmss) * PREVOYANCE_T2_RATE_CADRE, 2)
    return [
        ("APEC", apec),
        ("Prevoyance T1", prev_t1),
        ("Prevoyance T2", prev_t2),
    ]


TICKET_RESTO_VALUE_2020 = 8.50
TICKET_RESTO_EMPLOYER_MAX = 5.55
MUTUELLE_DEFAULT_MONTHLY = 60.0


def tickets_resto_employer(num_days, ticket_value=TICKET_RESTO_VALUE_2020):
    employer = min(ticket_value * 0.5, TICKET_RESTO_EMPLOYER_MAX)
    return round(employer * num_days, 2)


def tickets_resto_employee(num_days, ticket_value=TICKET_RESTO_VALUE_2020):
    return round(ticket_value * num_days - tickets_resto_employer(num_days, ticket_value), 2)


def mutuelle_employee(monthly_total=MUTUELLE_DEFAULT_MONTHLY, employer_share=0.5):
    return round(monthly_total * (1 - employer_share), 2)


def total(brut, year=2020):
    return round(sum(c.amount(brut, year) for c in REGISTRY), 2)


def deductible_total(brut, year=2020):
    return round(sum(c.amount(brut, year) for c in REGISTRY if c.deductible), 2)
