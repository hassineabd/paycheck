"""Cotisations sociales (employee side)."""

# CSG: 9.2% (6.8% deductible / 2.4% non-deductible) on brut * 0.9825
CSG_TOTAL_RATE = 0.092
CSG_DEDUCTIBLE_RATE = 0.068
CSG_ABATEMENT = 0.9825

# CRDS: 0.5% on the same assiette
CRDS_RATE = 0.005


def _assiette(brut_monthly):
    return brut_monthly * CSG_ABATEMENT


def csg_total(brut_monthly):
    return round(_assiette(brut_monthly) * CSG_TOTAL_RATE, 2)


def csg_deductible(brut_monthly):
    return round(_assiette(brut_monthly) * CSG_DEDUCTIBLE_RATE, 2)


def csg_non_deductible(brut_monthly):
    return round(csg_total(brut_monthly) - csg_deductible(brut_monthly), 2)


def crds(brut_monthly):
    return round(_assiette(brut_monthly) * CRDS_RATE, 2)


# Assurance maladie -- employee side, currently 0% in 2020 for non-cadres
# (kept here for clarity / future cadre handling)
MALADIE_RATE_NON_CADRE = 0.0


def maladie(brut_monthly):
    return round(brut_monthly * MALADIE_RATE_NON_CADRE, 2)
