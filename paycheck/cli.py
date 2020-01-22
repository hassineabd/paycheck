"""CLI entry point."""
import argparse
import sys

from paycheck.calculator import brut_to_net, ir_yearly


def parse_args():
    p = argparse.ArgumentParser(description="French salary calculator")
    p.add_argument("brut", type=float, help="monthly brut salary in EUR")
    p.add_argument("--year", type=int, default=2020)
    args = p.parse_args()

    if args.brut < 0:
        p.error("brut must be >= 0")
    if args.year < 2018 or args.year > 2025:
        p.error("year must be 2018..2025 (only 2020 brackets shipped for now)")
    return args


def main():
    args = parse_args()
    net = brut_to_net(args.brut)
    print("net mensuel: {:.2f} EUR".format(net))
    print("IR annuel:   {:.2f} EUR".format(ir_yearly(net * 12, args.year)))


if __name__ == "__main__":
    main()
