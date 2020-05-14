"""Money formatting helpers."""


def fmt_eur(amount):
    """Format euro amount with thousand separators."""
    return "{:,.2f} EUR".format(amount).replace(",", " ")


def fmt_pct(p):
    return "{:+.2f}%".format(p * 100)
