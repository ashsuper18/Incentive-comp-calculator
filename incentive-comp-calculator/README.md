# Incentive Compensation Calculator

Open-source tool to validate sales incentive attainment and payout — privately, offline, with exact maths.

**Python calculates. AI only explains.** Money maths is never left to a language model.

## Why
Incentive analysts often check payouts in manual Excel sheets. One formula error can change someone's pay. This tool gives a small, tested, transparent calculator anyone can audit and reuse.

## Features (v0.1)
- Attainment % from target and sales
- Payout curves: threshold, accelerator, cap and floor
- QC flags: missing target, negative sales, over-cap payout
- CSV in / CSV out
- Optional local explanation via Ollama (offline, no data leaves your machine)

## Quick start
```bash
python3 src/calculator.py examples/dummy.csv
```
Dummy data only. Never commit real company or employee data.

## Roadmap
- [ ] Generic country-rule templates (JSON)
- [ ] QC report (HTML)
- [ ] Simple web UI
- [ ] PyPI package

## Contributing
See CONTRIBUTING.md. Good first issues: docs, tests, new payout curves.

## Licence
MIT — see LICENSE.
