"""Render a payslip from a calculation."""
from paycheck.cotisations import REGISTRY, cadre_extras


def _items(brut, cadre):
    out = [(c.name, c.amount(brut)) for c in REGISTRY]
    if cadre:
        out.extend(cadre_extras(brut))
    return out


def render(brut, cadre=False):
    items = _items(brut, cadre)
    lines = []
    lines.append("=" * 55)
    lines.append("FICHE DE PAIE" + (" (cadre)" if cadre else ""))
    lines.append("=" * 55)
    lines.append("Brut mensuel:               {:>15.2f} EUR".format(brut))
    lines.append("-" * 55)
    total = 0.0
    for name, amount in items:
        total += amount
        lines.append("  {:<27} {:>15.2f} EUR".format(name, amount))
    lines.append("-" * 55)
    lines.append("Total cotisations:          {:>15.2f} EUR".format(total))
    lines.append("Net mensuel:                {:>15.2f} EUR".format(brut - total))
    lines.append("=" * 55)
    return "\n".join(lines)


def render_html(brut, cadre=False):
    from jinja2 import Environment, FileSystemLoader
    import os
    env = Environment(loader=FileSystemLoader(
        os.path.join(os.path.dirname(__file__), "templates")
    ))
    tpl = env.get_template("payslip.html")
    items = [{"name": n, "amount": a} for n, a in _items(brut, cadre)]
    total = sum(i["amount"] for i in items)
    return tpl.render(brut=brut, cadre=cadre, cotisations=items,
                      total=round(total, 2), net=round(brut - total, 2))


def render_pdf(brut, output_path, cadre=False):
    from weasyprint import HTML
    HTML(string=render_html(brut, cadre)).write_pdf(output_path)
