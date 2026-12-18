# Max401k 2027 — 2027 401(k) Limit, $155k Mandatory Roth Catch-Up & Solo 401(k) Calculators

Independent, 100% client-side US retirement and tax calculators built strictly on **IRS Notice 2026-66** (2027 tax year limits effective January 1, 2027).

- **Live Site**: https://max401k-2027.max401k-2027.workers.dev/
- **Zero-Telemetry Privacy**: Every calculation runs locally in your browser (`public/calc2027.js`).

## Verified 2027 IRS Notice 2026-66 Limits Covered
- **Standard 401(k) / 403(b) / Governmental 457 Limit**: `$25,500`
- **Age 50–59 & 64+ Catch-Up**: `$8,500` (`$34,000` total)
- **Age 60–63 SECURE 2.0 Super Catch-Up**: `$11,750` (`$37,250` total)
- **Mandatory Roth Catch-Up Prior-Year (2026) FICA Wage Threshold**: `$155,000`
- **Total Defined Contribution 415(c) Limit (Solo 401(k))**: `$75,000` base (`$83,500` age 50+ / `$86,750` ages 60–63)

## Local Build & Verification

```bash
python3 scripts/build_site.py
node tests/test_calc2027.mjs
```
