"""CLI entry point."""
import argparse
import json

from paycheck import payslip
from paycheck.cotisations import REGISTRY, cadre_extras


def parse_args():
    p = argparse.ArgumentParser(description="French salary calculator")
    p.add_argument("brut", type=float)
    p.add_argument("--year", type=int, default=2020)
    p.add_argument("--cadre", action="store_true")
    p.add_argument("--format", choices=["text", "html", "pdf", "json"], default="text")
    p.add_argument("--out")
    args = p.parse_args()
    if args.brut < 0:
        p.error("brut must be >= 0")
    if args.format == "pdf" and not args.out:
        p.error("--out required for pdf")
    return args


def to_dict(brut, cadre):
    items = [{"name": c.name, "amount": c.amount(brut)} for c in REGISTRY]
    if cadre:
        items.extend({"name": n, "amount": a} for n, a in cadre_extras(brut))
    total = sum(i["amount"] for i in items)
    return {
        "brut": brut,
        "cadre": cadre,
        "cotisations": items,
        "total": round(total, 2),
        "net": round(brut - total, 2),
    }


def main():
    args = parse_args()
    if args.format == "text":
        print(payslip.render(args.brut, cadre=args.cadre))
    elif args.format == "html":
        print(payslip.render_html(args.brut, cadre=args.cadre))
    elif args.format == "pdf":
        payslip.render_pdf(args.brut, args.out, cadre=args.cadre)
        print("saved", args.out)
    elif args.format == "json":
        print(json.dumps(to_dict(args.brut, args.cadre), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
