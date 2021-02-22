"""Year-specific runtime data (PMSS, rates that vary)."""
from paycheck.tax_brackets import load


def pmss(year):
    return load(year)["pmss_monthly"]
