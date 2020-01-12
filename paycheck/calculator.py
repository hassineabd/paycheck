"""Salary calculator -- brut to net."""

GLOBAL_COTISATION_RATE = 0.22


def brut_to_net(brut_monthly):
    # round to 2 decimals (cents) to avoid float ugliness
    return round(brut_monthly * (1 - GLOBAL_COTISATION_RATE), 2)
