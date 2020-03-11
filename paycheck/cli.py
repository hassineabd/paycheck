"""CLI entry point."""
import argparse
import sys

from paycheck.calculator import brut_to_net, ir_yearly
from paycheck import payslip


def parse_args():
    p = argparse.ArgumentParser(description="French salary calculator")
    p.add_argument("brut", type=float, help="monthly brut salary in EUR")
    p.add_argument("--year", type=int, default=2020)
    p.add_argument("--format", choices=["text", "html", "pdf"], default="text")
    p.add_argument("--out", help="output path (required for pdf)")
    args = p.parse_args()

    if args.brut < 0:
        p.error("brut must be >= 0")
    if args.format == "pdf" and not args.out:
        p.error("--out is required when --format pdf")
    return args


def main():
    args = parse_args()
    if args.format == "text":
        print(payslip.render(args.brut))
    elif args.format == "html":
        print(payslip.render_html(args.brut))
    elif args.format == "pdf":
        payslip.render_pdf(args.brut, args.out)
        print("saved", args.out)


if __name__ == "__main__":
    main()


# convenience helpers (used by tests)
def render_text(brut):
    return payslip.render(brut)
