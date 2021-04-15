"""CLI entry point."""
import argparse
import csv
import io
import json

from paycheck import payslip
from paycheck.cotisations import REGISTRY, cadre_extras
from paycheck.core.computation import compute as _compute


def parse_args():
    p = argparse.ArgumentParser(description="French salary calculator")
    p.add_argument("brut", type=float)
    from datetime import date
    p.add_argument("--year", type=int, default=date.today().year)
    p.add_argument("--cadre", action="store_true")
    p.add_argument("--format", choices=["text", "html", "pdf", "json", "csv"], default="text")
    p.add_argument("--out")
    p.add_argument("--pas-rate", type=float, help="taux PAS personnalise")
    args = p.parse_args()
    if args.brut < 0:
        p.error("brut must be >= 0")
    if args.format == "pdf" and not args.out:
        p.error("--out required for pdf")
    return args


def to_dict(brut, cadre, year=2021):
    return _compute(brut, cadre, year)

def _to_dict_legacy(brut, cadre, year=2021):
    items = [{"name": c.name, "amount": c.amount(brut, year)} for c in REGISTRY]
    if cadre:
        items.extend({"name": n, "amount": a} for n, a in cadre_extras(brut, year))
    total = sum(i["amount"] for i in items)
    return {
        "year": year,
        "brut": brut,
        "cadre": cadre,
        "cotisations": items,
        "total": round(total, 2),
        "net": round(brut - total, 2),
    }


def to_csv(d):
    buf = io.StringIO()
    w = csv.writer(buf, quoting=csv.QUOTE_NONNUMERIC)
    w.writerow(["name", "amount"])
    for c in d["cotisations"]:
        w.writerow([c["name"], c["amount"]])
    w.writerow(["TOTAL", d["total"]])
    w.writerow(["NET",   d["net"]])
    return buf.getvalue()


def main():
    args = parse_args()
    d = to_dict(args.brut, args.cadre, args.year) if args.format in ("json", "csv") else None
    if args.format == "text":
        print(payslip.render(args.brut, cadre=args.cadre))
    elif args.format == "html":
        print(payslip.render_html(args.brut, cadre=args.cadre))
    elif args.format == "pdf":
        payslip.render_pdf(args.brut, args.out, cadre=args.cadre)
        print("saved", args.out)
    elif args.format == "json":
        print(json.dumps(d, indent=2, ensure_ascii=False))
    elif args.format == "csv":
        print(to_csv(d), end="")


if __name__ == "__main__":
    main()
