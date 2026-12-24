# Max401k 2027 — Official IRS Notice 2026-66 & Rev. Proc. 2026-24 Calculators + Remote MCP Server

Independent, 100% deterministic US 2027 retirement & federal tax calculator suite — available both as a privacy-first 13-page web app and as an **Official MCP Registry Streamable HTTP Server (`cc.eu.gaoyaguo/us-retirement-2027`)**.

- **Live Web App**: https://max401k-2027.max401k-2027.workers.dev/
- **Zero-Install Remote MCP Endpoint**: `https://max401k-2027.max401k-2027.workers.dev/mcp` (Streamable HTTP JSON-RPC 2.0)

## Verified 2027 IRS Figures Covered
- **401(k) / 403(b) / 457(b)**: `$25,500` base / `$34,000` age 50+ / `$37,250` ages 60–63 Super Catch-Up + Employer Match True-Up Trap detection
- **Mandatory Roth Catch-Up Threshold**: `$155,000` prior-year (2026) W-2 Box 3 FICA wages
- **Solo 401(k) 415(c) Limit**: `$75,000` base / `$83,500` age 50+ / `$86,750` ages 60–63 (Schedule C & S-Corp)
- **Roth IRA (`$7,500`/`$8,600`)**: `$158k–$173k` Single / `$250k–$260k` MFJ phase-out + Form 8606 Pro-Rata calculator
- **HSA (IRS Rev. Proc. 2026-24)**: `$4,500` Individual / `$9,000` Family / `+$1,000` age 55+
- **403(b) + Governmental 457(b) Double-Dip**: up to `$51,000` / `$68,000` / `$74,500`

## Connect via Remote MCP (Zero Install)

```json
{
  "mcpServers": {
    "us-retirement-2027": {
      "url": "https://max401k-2027.max401k-2027.workers.dev/mcp"
    }
  }
}
```

## Local Build & Tests

```bash
python3 scripts/build_site.py
node tests/test_calc2027.mjs
```
