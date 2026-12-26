# IC Tool Build Plan (26 Dec 2026)
Demo in 3–4 months; client-reliable 9–12+ months. Estimates reviewed per phase.

## V1 scope
CSV upload (reps/targets/sales), validation (missing/duplicate/invalid), one plan (product weights, payout curve, cap), results table, one-page rep statement, CSV export.
Not yet: rep logins, multi-client, CRM/HR integrations, goal setting, segmentation, sizing.

## Example curve (test rules, IC expert to confirm)
- Below 80% attainment: 0%
- 80% → 50% payout, straight line to 100% → 100%
- Above 100%: +2% payout per +1% attainment, cap 200%
- Products calculated separately, combined by weight
- Check: A 60%×120% + B 40%×75% = 102% of 100,000 = 102,000 ✓

## Phases
1–2 Excel model, 20 dummy reps, IC expert approves payouts
3–4 Python/SQL/Git basics, load CSV
5–8 Calculation + validation, match Excel for all 20
9–12 Upload/results/statement screens (Streamlit)
13–16 Fix, demo to 5–10 IC/sales-ops people, rank feedback

## Rules
Dummy data only until security review. No copied company code/data/designs. Rules in settings file, not code. Re-run 20-rep test after every change. Weekly demo + next step. Someone other than builder checks payouts.

## After demo
Logins, audit history, mid-period territory changes, split credit; goal setting only after IC results dependable.
