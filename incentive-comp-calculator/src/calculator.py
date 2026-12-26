"""Exact incentive payout calculator. Python does maths; AI only explains."""
import csv, sys

def payout(target, sales, base, threshold=80, cap_pct=200):
    """Return (attainment_pct, payout_amount, qc_flags)."""
    flags = []
    if target <= 0:
        return 0.0, 0.0, ["missing_or_zero_target"]
    if sales < 0:
        flags.append("negative_sales")
    attainment = sales / target * 100
    if attainment < threshold:
        amount = 0.0
    elif attainment < 100:
        amount = base * attainment / 100
    else:  # accelerator: 1.5x above target
        amount = base * (1 + (attainment - 100) / 100 * 1.5)
    cap = base * cap_pct / 100
    if amount > cap:
        amount = cap
        flags.append("capped")
    return round(attainment, 2), round(amount, 2), flags

def main(path):
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            att, amt, flags = payout(float(row["target"]), float(row["sales"]), float(row["base"]))
            print(f'{row["name"]}: attainment {att}%, payout {amt}, flags {flags or "ok"}')

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "examples/dummy.csv")
