#!/usr/bin/env python3
"""Estimate MISP capacity from a representative workload measurement."""

import argparse
from decimal import Decimal, DecimalException, ROUND_CEILING


def nonnegative_number(text):
    try:
        value = Decimal(text)
    except DecimalException:
        raise argparse.ArgumentTypeError("enter a finite, non-negative number") from None
    if not value.is_finite() or value < 0:
        raise argparse.ArgumentTypeError("enter a finite, non-negative number")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--peak-cpu", type=nonnegative_number, required=True,
                        help="measured peak CPU use in busy core equivalents")
    parser.add_argument("--peak-ram-gib", type=nonnegative_number, required=True,
                        help="measured peak RAM use in GiB")
    parser.add_argument("--used-storage-gib", type=nonnegative_number, required=True,
                        help="current used storage in GiB")
    parser.add_argument("--daily-growth-gib", type=nonnegative_number, required=True,
                        help="average daily net storage growth in GiB, or zero if steady")
    parser.add_argument("--days", type=nonnegative_number, required=True,
                        help="number of days to plan for")
    parser.add_argument("--maintenance-gib", type=nonnegative_number, required=True,
                        help="extra temporary storage required at peak, in GiB")
    parser.add_argument("--headroom-percent", type=nonnegative_number, required=True,
                        help="percentage of capacity to keep free at peak, below 100")
    args = parser.parse_args()

    if args.peak_cpu == 0 or args.peak_ram_gib == 0:
        parser.error("peak CPU and RAM measurements must be greater than zero")
    if args.headroom_percent >= 100:
        parser.error("headroom must be below 100 percent")

    try:
        usable_fraction = (100 - args.headroom_percent) / 100
        peak_storage = args.used_storage_gib + args.daily_growth_gib * args.days + args.maintenance_gib
        cpu, ram, storage = (
            (peak / usable_fraction).to_integral_value(rounding=ROUND_CEILING)
            for peak in (args.peak_cpu, args.peak_ram_gib, peak_storage)
        )
    except DecimalException:
        parser.error("measurements and headroom must yield finite capacity estimates")

    print(f"CPU cores: {cpu:f}")
    print(f"RAM: {ram:f} GiB")
    print(f"Storage: {storage:f} GiB")


if __name__ == "__main__":
    main()
