"""Cotisations sociales (employee side)."""

# Contribution Sociale Generalisee
# total = 9.2% on (brut * 0.9825) -- 1.75% abatement on the assiette
CSG_RATE = 0.092
CSG_ABATEMENT = 0.9825


def csg(brut_monthly):
    return round(brut_monthly * CSG_ABATEMENT * CSG_RATE, 2)
