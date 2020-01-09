"""Salary calculator -- brut to net."""

# rough estimate, real calc comes later
GLOBAL_COTISATION_RATE = 0.22


def brut_to_net(brut_monthly):
    return brut_monthly * (1 - GLOBAL_COTISATION_RATE)
