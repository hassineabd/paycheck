"""Cotisations sociales (employee side)."""

CSG_TOTAL_RATE = 0.092
CSG_DEDUCTIBLE_RATE = 0.068
CSG_ABATEMENT = 0.9825
CRDS_RATE = 0.005

# Maladie: 0% non-cadre en 2020, mais reste due dans certaines régions (Alsace-Moselle 1.5%)
# pour l'instant on prend que le cas standard
MALADIE_RATE_DEFAULT = 0.0
MALADIE_RATE_ALSACE_MOSELLE = 0.015


def _assiette_csg(brut_monthly):
    return brut_monthly * CSG_ABATEMENT


def csg_total(brut):
    return round(_assiette_csg(brut) * CSG_TOTAL_RATE, 2)


def csg_deductible(brut):
    return round(_assiette_csg(brut) * CSG_DEDUCTIBLE_RATE, 2)


def csg_non_deductible(brut):
    return round(csg_total(brut) - csg_deductible(brut), 2)


def crds(brut):
    return round(_assiette_csg(brut) * CRDS_RATE, 2)


def maladie(brut, region="default"):
    rate = MALADIE_RATE_ALSACE_MOSELLE if region == "alsace-moselle" else MALADIE_RATE_DEFAULT
    return round(brut * rate, 2)


# Cadres pay APEC and additional retraite layers (handled later)
def is_cadre_extra(brut, is_cadre):
    """Placeholder for cadre-specific extra cotisations."""
    if not is_cadre:
        return 0.0
    # TODO: APEC, retraite complementaire AGIRC
    return 0.0


# Assurance vieillesse plafonnee: 6.90% on brut up to PMSS
# Assurance vieillesse deplafonnee: 0.40% on full brut
PMSS_2020 = 3428
VIEILLESSE_PLAFONNEE_RATE = 0.069
VIEILLESSE_DEPLAFONNEE_RATE = 0.004


def vieillesse_plafonnee(brut, year=2020):
    pmss = PMSS_2020  # only 2020 supported for now
    capped = min(brut, pmss)
    return round(capped * VIEILLESSE_PLAFONNEE_RATE, 2)


def vieillesse_deplafonnee(brut):
    return round(brut * VIEILLESSE_DEPLAFONNEE_RATE, 2)


# Assurance chomage: 0% employee in 2019+, but here for completeness
CHOMAGE_RATE = 0.0


def chomage(brut):
    return round(brut * CHOMAGE_RATE, 2)


# AGS, retraite complementaire ARRCO -- non-cadre layers
ARRCO_T1_RATE = 0.0315       # tranche 1 (up to PMSS)
ARRCO_T2_RATE = 0.0865       # tranche 2 (PMSS to 8 PMSS)


def arrco_t1(brut):
    capped = min(brut, PMSS_2020)
    return round(capped * ARRCO_T1_RATE, 2)


def arrco_t2(brut):
    if brut <= PMSS_2020:
        return 0.0
    t2 = max(0, min(brut, 8 * PMSS_2020) - PMSS_2020)
    return round(t2 * ARRCO_T2_RATE, 2)
