"""Render a text payslip from a calculation."""
from paycheck.cotisations import REGISTRY


def render(brut):
    lines = []
    lines.append("=" * 50)
    lines.append("FICHE DE PAIE")
    lines.append("=" * 50)
    lines.append("Brut mensuel:           {:>10.2f} EUR".format(brut))
    lines.append("-" * 50)
    total = 0.0
    for c in REGISTRY:
        amount = c.amount(brut)
        total += amount
        lines.append("{:<25} {:>10.2f} EUR".format(c.name, amount))
    lines.append("-" * 50)
    lines.append("Total cotisations:      {:>10.2f} EUR".format(total))
    lines.append("Net mensuel:            {:>10.2f} EUR".format(brut - total))
    lines.append("=" * 50)
    return "\n".join(lines)
