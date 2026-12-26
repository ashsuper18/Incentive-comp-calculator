"""Exact incentive payout calculator. Python does maths; AI only explains.

Curve (v0.2, per build plan): <80% attainment = 0; 80%->50%, linear to
100%->100%; above 100% +2% payout per +1% attainment; cap 200%.
"""
import csv, sys

def payout_pct(attainment):
    if attainment < 80:
        return 0.0
    if attainment <= 100:
        return 50 + (attainment - 80) * 2.5
    return min(100 + (attainment - 100) * 2, 200.0)

def payout(target, sales, base):
    """Return (attainment_pct, payout_amount, qc_flags)."""
    if target <= 0:
        return 0.0, 0.0, ["missing_or_zero_target"]
    flags = ["negative_sales"] if sales < 0 else []
    attainment = sales / target * 100
    amount = base * payout_pct(attainment) / 100
    if payout_pct(attainment) >= 200:
        flags.append("capped")
    return round(attainment, 2), round(amount, 2), flags

def weighted_payout(products, target_incentive):
    """products: [(weight_pct, attainment_pct), ...] -> (total_pct, amount)"""
    total_weight = sum(w for w, _ in products)
    if abs(total_weight - 100) > 0.01:
        raise ValueError(f"weights must sum to 100, got {total_weight}")
    total_pct = sum(w / 100 * payout_pct(a) for w, a in products)
    return round(total_pct, 2), round(target_incentive * total_pct / 100, 2)

def main(path):
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            att, amt, flags = payout(float(row["target"]), float(row["sales"]), float(row["base"]))
            print(f'{row["name"]}: attainment {att}%, payout {amt}, flags {flags or "ok"}')

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "examples/dummy.csv")
