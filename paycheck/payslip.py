"""Render a text payslip from a calculation."""
from paycheck.cotisations import REGISTRY


def render(brut):
    lines = []
    lines.append("=" * 55)
    lines.append("FICHE DE PAIE")
    lines.append("=" * 55)
    lines.append("Brut mensuel:               {:>15.2f} EUR".format(brut))
    lines.append("-" * 55)
    total = 0.0
    for c in REGISTRY:
        amount = c.amount(brut)
        total += amount
        lines.append("  {:<27} {:>15.2f} EUR".format(c.name, amount))
    lines.append("-" * 55)
    lines.append("Total cotisations:          {:>15.2f} EUR".format(total))
    lines.append("Net mensuel:                {:>15.2f} EUR".format(brut - total))
    lines.append("=" * 55)
    return "\n".join(lines)


def render_html(brut):
    from jinja2 import Environment, FileSystemLoader
    import os
    env = Environment(loader=FileSystemLoader(
        os.path.join(os.path.dirname(__file__), "templates")
    ))
    tpl = env.get_template("payslip.html")
    items = [{"name": c.name, "amount": c.amount(brut)} for c in REGISTRY]
    total = sum(i["amount"] for i in items)
    return tpl.render(brut=brut, cotisations=items, total=round(total, 2),
                      net=round(brut - total, 2))


def render_pdf(brut, output_path):
    """Render html then convert to PDF via weasyprint."""
    from weasyprint import HTML
    html = render_html(brut)
    HTML(string=html).write_pdf(output_path)
