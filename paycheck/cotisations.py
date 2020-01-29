"""Cotisations sociales (employee side)."""

# CSG: 9.2% total on brut * 0.9825
# - 6.8% deductible from imposable
# - 2.4% non-deductible
CSG_TOTAL_RATE = 0.092
CSG_DEDUCTIBLE_RATE = 0.068
CSG_ABATEMENT = 0.9825


def _assiette(brut_monthly):
    return brut_monthly * CSG_ABATEMENT


def csg_total(brut_monthly):
    return round(_assiette(brut_monthly) * CSG_TOTAL_RATE, 2)


def csg_deductible(brut_monthly):
    return round(_assiette(brut_monthly) * CSG_DEDUCTIBLE_RATE, 2)


def csg_non_deductible(brut_monthly):
    return round(csg_total(brut_monthly) - csg_deductible(brut_monthly), 2)
