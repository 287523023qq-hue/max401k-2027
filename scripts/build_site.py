#!/usr/bin/env python3
"""Build Max401k 2027 — High-CPC US 2027 Retirement & IRS Notice 2026-66 Calculator Suite.

9 original, substantial, AdSense-ready pages (editorial finance design, WCAG AAA contrast,
100% client-side privacy-first calculation, zero API cost, CSV payroll export, JSON-LD).
"""
from __future__ import annotations

import json
import pathlib

ROOT = pathlib.Path("/Users/guopeng/.gemini/antigravity/scratch/max401k-2027")
PUBLIC = ROOT / "public"
BASE = "https://max401k-2027.max401k-2027.workers.dev"
INDEXNOW_KEY = "7f4c9a2e8b1d4f6a9c3e5b7d2a8f1c4e"
TODAY = "2026-12-18"

CSS = """
:root {
  --bg: #fafafa;
  --surface: #ffffff;
  --surface-2: #f4f4f5;
  --fg: #18181b;
  --muted: #52525b;
  --accent: #047857;
  --accent-bg: #ecfdf5;
  --accent-border: #a7f3d0;
  --warn-fg: #92400e;
  --warn-bg: #fffbeb;
  --danger-fg: #991b1b;
  --danger-bg: #fef2f2;
  --border: rgba(24, 24, 27, 0.10);
}
* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0;
  background: var(--bg); color: var(--fg);
  font-family: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  line-height: 1.65; -webkit-font-smoothing: antialiased;
}
code, .mono { font-family: "JetBrains Mono", ui-monospace, SFMono-Regular, monospace; }
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
a:focus-visible, button:focus-visible, input:focus-visible, select:focus-visible {
  outline: 2px solid var(--accent); outline-offset: 2px;
}
.wrap { max-width: 1080px; margin: 0 auto; padding: 20px 20px 72px; }
header.top {
  display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between;
  gap: 14px; padding-bottom: 16px; margin-bottom: 28px;
  border-bottom: 1px solid var(--border);
}
.brand { display: inline-flex; align-items: center; gap: 10px; font-weight: 700; color: var(--fg); font-size: 16px; }
.nav { display: flex; flex-wrap: wrap; gap: 6px; font-size: 14px; }
.nav a { color: var(--muted); padding: 6px 10px; border-radius: 8px; transition: background .15s ease, color .15s ease; }
.nav a:hover, .nav a.active { color: var(--fg); background: var(--surface-2); text-decoration: none; font-weight: 600; }
h1 { font-size: clamp(28px, 4vw, 40px); line-height: 1.16; letter-spacing: -0.025em; margin: 10px 0 12px; color: var(--fg); }
h2 { font-size: 21px; letter-spacing: -0.015em; margin: 0 0 12px; color: var(--fg); }
h3 { font-size: 16px; margin: 16px 0 8px; color: var(--fg); }
.lead { color: var(--muted); font-size: 16px; max-width: 760px; margin: 0 0 24px; }
.badge {
  display: inline-flex; align-items: center; gap: 6px; padding: 4px 10px; border-radius: 999px;
  font-size: 12px; font-weight: 600; background: var(--accent-bg); color: var(--accent);
  border: 1px solid var(--accent-border);
}
.badge-warn { background: var(--warn-bg); color: var(--warn-fg); border-color: #fde68a; }
.badge-danger { background: var(--danger-bg); color: var(--danger-fg); border-color: #fecaca; }
.card {
  background: var(--surface); border: 1px solid var(--border); border-radius: 16px;
  padding: 22px; box-shadow: 0 1px 2px rgba(24,24,27,0.04);
}
.bento { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); gap: 18px; }
.span-7 { grid-column: span 7; }
.span-5 { grid-column: span 5; }
.span-6 { grid-column: span 6; }
.span-8 { grid-column: span 8; }
.span-4 { grid-column: span 4; }
.span-12 { grid-column: span 12; }
@media (max-width: 840px) { .span-7, .span-5, .span-6, .span-8, .span-4 { grid-column: span 12; } }
.form-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
@media (max-width: 600px) { .form-grid { grid-template-columns: 1fr; } }
label { display: block; font-size: 13px; font-weight: 600; color: var(--muted); margin-bottom: 5px; }
input[type="number"], select {
  width: 100%; background: var(--bg); color: var(--fg); border: 1px solid rgba(24,24,27,0.16);
  border-radius: 10px; padding: 10px 12px; font-size: 15px; font-family: inherit;
}
.kpi-row { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin: 16px 0; }
@media (max-width: 640px) { .kpi-row { grid-template-columns: 1fr; } }
.kpi { background: var(--bg); border: 1px solid var(--border); border-radius: 12px; padding: 14px; }
.kpi .lbl { font-size: 12px; color: var(--muted); font-weight: 500; }
.kpi .val { font-size: 24px; font-weight: 700; margin-top: 4px; font-family: "JetBrains Mono", monospace; color: var(--fg); }
.alert { padding: 14px 16px; border-radius: 12px; font-size: 14px; margin: 14px 0; border: 1px solid; }
.alert-danger { background: var(--danger-bg); color: var(--danger-fg); border-color: #fecaca; }
.alert-ok { background: var(--accent-bg); color: var(--accent); border-color: var(--accent-border); }
.alert-warn { background: var(--warn-bg); color: var(--warn-fg); border-color: #fde68a; }
.btn {
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  padding: 10px 16px; border-radius: 10px; font-size: 14px; font-weight: 600; cursor: pointer;
  border: 1px solid var(--border); background: var(--surface-2); color: var(--fg);
  transition: transform .15s ease, background .15s ease;
}
.btn:hover { background: #e4e4e7; color: #18181b; text-decoration: none; }
.btn:active { transform: scale(0.98); }
.btn-primary { background: #047857; color: #ffffff; border-color: transparent; }
.btn-primary:hover { background: #065f46; color: #ffffff; }
table { width: 100%; border-collapse: collapse; font-size: 13px; margin-top: 10px; }
th, td { text-align: left; padding: 9px 10px; border-bottom: 1px solid var(--border); }
th { font-size: 12px; text-transform: uppercase; letter-spacing: 0.03em; color: var(--muted); background: var(--bg); }
.prose p { color: var(--muted); margin: 0 0 12px; font-size: 15px; }
.prose ul { color: var(--muted); padding-left: 20px; margin: 0 0 14px; font-size: 15px; }
.prose li { margin-bottom: 6px; }
footer {
  margin-top: 56px; padding-top: 22px; border-top: 1px solid var(--border);
  display: flex; flex-wrap: wrap; justify-content: space-between; gap: 14px;
  font-size: 13px; color: var(--muted);
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
}
"""

SVG_ICON = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#047857" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 15V9"/><path d="M12 15v-4"/><path d="M16 15V7"/></svg>'


def layout(title: str, desc: str, path_slug: str, active: str, body: str, ld_list: list[dict] | None = None, load_calc: bool = True) -> str:
    canonical = f"{BASE}{path_slug}"
    ld_html = "\n".join(f'  <script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld_list or []))
    calc_tag = '  <script src="/calc2027.js"></script>' if load_calc else ""
    nav_items = [
        ("home", "/", "401(k) Planner"),
        ("roth", "/roth-catch-up-155k/", "$155k Roth"),
        ("super", "/super-catch-up-60-63/", "60–63 Super"),
        ("solo", "/solo-401k-2027/", "Solo 401(k)"),
        ("ira", "/roth-ira-backdoor-2027/", "Roth IRA"),
        ("hsa", "/hsa-2027/", "2027 HSA"),
        ("dd", "/403b-457b-double-dip-2027/", "403(b)+457"),
        ("tax", "/2027-tax-brackets/", "Tax Brackets"),
    ]
    nav_html = "\n".join(f'<a href="{href}" class="{"active" if active == k else ""}">{lbl}</a>' for k, href, lbl in nav_items)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <link rel="canonical" href="{canonical}" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:type" content="website" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <style>{CSS}</style>
{ld_html}
</head>
<body>
  <div class="wrap">
    <header class="top">
      <a class="brand" href="/">{SVG_ICON}<span>Max401k 2027</span></a>
      <nav class="nav" aria-label="Primary navigation">{nav_html}</nav>
    </header>
    <main>
{body}
    </main>
    <footer>
      <span>© 2026–2027 Max401k 2027 · Independent Educational Calculators Built on IRS Notice 2026-66</span>
      <span>
        <a href="/about/">About</a> ·
        <a href="/contact/">Contact</a> ·
        <a href="/privacy/">Privacy Policy</a> ·
        <a href="/disclaimer/">Financial Disclaimer</a>
      </span>
    </footer>
  </div>
{calc_tag}
</body>
</html>
"""


def write_page(rel: str, html_str: str) -> None:
    p = PUBLIC / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html_str, encoding="utf-8")


def build_home() -> None:
    body = """
      <span class="badge">Updated for IRS Notice 2026-66 · 2027 Tax Year Limits</span>
      <h1>2027 401(k) Paycheck, Catch-Up &amp; Match True-Up Calculator</h1>
      <p class="lead">Calculate your exact per-paycheck 401(k) deferral percentage for the official 2027 IRS limits ($25,500 standard, $34,000 age 50+, $37,250 ages 60–63), detect employer match true-up forfeiture traps, and check whether the $155,000 Mandatory Roth Catch-Up rule applies to you.</p>

      <div class="bento">
        <section class="card span-7" aria-label="2027 401k paycheck inputs and results">
          <h2>1. Enter Your 2027 Payroll Profile</h2>
          <div class="form-grid">
            <div><label for="f-age">Your Age at End of 2027</label><input id="f-age" type="number" min="18" max="85" value="55" /></div>
            <div><label for="f-sal">2027 Annual Base Salary ($)</label><input id="f-sal" type="number" min="10000" step="1000" value="185000" /></div>
            <div><label for="f-fica">Prior-Year (2026) W-2 Box 3 FICA Wages ($)</label><input id="f-fica" type="number" min="0" step="1000" value="175000" /></div>
            <div>
              <label for="f-freq">Pay Frequency</label>
              <select id="f-freq">
                <option value="26" selected>Biweekly (26 paychecks / yr)</option>
                <option value="24">Semimonthly (24 paychecks / yr)</option>
                <option value="12">Monthly (12 paychecks / yr)</option>
                <option value="52">Weekly (52 paychecks / yr)</option>
              </select>
            </div>
            <div><label for="f-mcap">Employer Match Up To (% of Pay)</label><input id="f-mcap" type="number" min="0" max="20" step="0.5" value="4" /></div>
            <div><label for="f-mrate">Employer Match Rate (%)</label><input id="f-mrate" type="number" min="0" max="200" step="25" value="100" /></div>
            <div>
              <label for="f-tu">Does Your Plan Have Year-End True-Up?</label>
              <select id="f-tu">
                <option value="no" selected>No / Unsure (Simulate True-Up Trap)</option>
                <option value="yes">Yes (Guaranteed Annual True-Up)</option>
              </select>
            </div>
            <div><label for="f-pct">Test Custom Deferral % (Optional, 0 = Optimal)</label><input id="f-pct" type="number" min="0" max="75" step="0.5" value="0" /></div>
          </div>

          <div id="h-alerts"></div>

          <div class="kpi-row">
            <div class="kpi"><div class="lbl">Your 2027 Employee Max</div><div class="val" id="k-lim">—</div></div>
            <div class="kpi"><div class="lbl">Optimal Per-Paycheck %</div><div class="val" id="k-pct" style="color:var(--accent);">—</div></div>
            <div class="kpi"><div class="lbl">Optimal $ / Paycheck</div><div class="val" id="k-pp">—</div></div>
          </div>

          <div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:10px;">
            <button type="button" class="btn btn-primary" id="btn-csv">Download 2027 Paycheck Schedule (.CSV)</button>
            <button type="button" class="btn" id="btn-trap">Test Front-Loading Trap (35% Deferral)</button>
            <button type="button" class="btn" id="btn-reset">Reset to Optimal Pace</button>
          </div>
        </section>

        <aside class="card span-5" aria-label="2027 IRS Notice 2026-66 quick limits table">
          <h2>Official 2027 IRS 401(k) Limits</h2>
          <p style="font-size:13px;color:var(--muted);margin-top:0;">Per IRS Notice 2026-66 (effective January 1, 2027 for 401(k), 403(b), governmental 457, and TSP):</p>
          <table>
            <thead><tr><th>Rule / Age Tier</th><th>2026</th><th>2027 Limit</th></tr></thead>
            <tbody>
              <tr><td>Standard Elective Deferral</td><td>$24,500</td><td><strong>$25,500</strong></td></tr>
              <tr><td>Age 50–59 &amp; 64+ Catch-Up</td><td>$8,000</td><td><strong>$8,500</strong> ($34,000 total)</td></tr>
              <tr><td>Ages 60–63 Super Catch-Up</td><td>$11,250</td><td><strong>$11,750</strong> ($37,250 total)</td></tr>
              <tr><td>Total 415(c) Limit (Base)</td><td>$72,000</td><td><strong>$75,000</strong></td></tr>
              <tr><td>Mandatory Roth FICA Cliff</td><td>$150,000</td><td><strong>$155,000</strong> (2026 wages)</td></tr>
            </tbody>
          </table>
          <h3 style="margin-top:18px;">Specialized 2027 Calculators</h3>
          <ul style="padding-left:18px;font-size:14px;margin:0;">
            <li><a href="/roth-catch-up-155k/">2027 $155k Mandatory Roth Catch-Up Tax Impact →</a></li>
            <li><a href="/super-catch-up-60-63/">Ages 60–63 $11,750 Super Catch-Up Planner →</a></li>
            <li><a href="/solo-401k-2027/">2027 Solo 401(k) $75,000 / $86,750 Calculator →</a></li>
            <li><a href="/roth-ira-backdoor-2027/">2027 Roth IRA Phase-Out &amp; Backdoor Pro-Rata →</a></li>
            <li><a href="/hsa-2027/">2027 HSA $4,500 / $9,000 / $10,000 Optimizer →</a></li>
            <li><a href="/403b-457b-double-dip-2027/">2027 403(b) + 457(b) $74,500 Double-Dip →</a></li>
            <li><a href="/2027-tax-brackets/">2027 Federal Income Tax Brackets Simulator →</a></li>
          </ul>
        </aside>

        <section class="card span-12" aria-label="2027 paycheck by paycheck preview">
          <h2>2. 2027 Paycheck-by-Paycheck Deferral &amp; Match Schedule</h2>
          <div style="overflow-x:auto;">
            <table>
              <thead>
                <tr><th>Paycheck #</th><th>Gross Pay</th><th>Employee Deferral</th><th>Base Portion</th><th>Catch-Up Portion</th><th>Catch-Up Tax Type</th><th>Employer Match</th><th>YTD Employee</th></tr>
              </thead>
              <tbody id="h-tbody"></tbody>
            </table>
          </div>
        </section>

        <article class="card span-12 prose">
          <h2>Why Planning Your 2027 401(k) Paycheck Percentage Before January 1 Matters</h2>
          <p>Under <strong>IRS Notice 2026-66</strong>, the standard employee elective deferral limit rises by $1,000 to <strong>$25,500</strong> in 2027, while the age 50+ catch-up rises to <strong>$8,500</strong> and the SECURE 2.0 Super Catch-Up for workers turning ages 60, 61, 62, or 63 in 2027 increases to <strong>$11,750</strong> (allowing up to <strong>$37,250</strong> in employee deferrals alone).</p>
          <h3>The Two Costliest 2027 Payroll Mistakes</h3>
          <ul>
            <li><strong>The Employer Match True-Up Trap:</strong> Many corporate 401(k) plans calculate employer matching strictly on a <em>per-paycheck</em> basis. If you front-load your contributions (for instance, deferring 35% of salary and hitting your $25,500 or $34,000 limit by August), your employee deferrals stop to $0 for the remaining pay periods—and unless your plan explicitly includes an annual year-end "true-up" clause, you permanently forfeit employer matching dollars on every remaining paycheck of the year.</li>
            <li><strong>The $155,000 Mandatory Roth Catch-Up Surprise:</strong> If your prior-year (2026) Social Security / FICA wages (W-2 Box 3) from the same employer exceeded <strong>$155,000</strong>, federal law requires 100% of your 2027 catch-up dollars ($8,500 or $11,750) to be contributed on a <strong>Roth (after-tax)</strong> basis rather than pre-tax. Failing to plan for this reduces net take-home pay in late 2027 once your payroll crosses the $25,500 base cap.</li>
          </ul>
          <p>All calculations run 100% locally in your browser. Zero personal financial inputs are sent to any server. Read our complete <a href="/guide-irs-notice-2026-66/">IRS Notice 2026-66 Plain-English Guide</a> for edge cases including job changes and multiple W-2 employers.</p>
        </article>
      </div>

      <script>
      window.addEventListener('DOMContentLoaded', () => {
        const ids = ['f-age','f-sal','f-fica','f-freq','f-mcap','f-mrate','f-tu','f-pct'];
        const el = Object.fromEntries(ids.map(i => [i, document.getElementById(i)]));
        const fmt = n => '$' + Number(n).toLocaleString('en-US', { minimumFractionDigits: 0, maximumFractionDigits: 2 });
        let lastPlan = null;

        function render() {
          const customPct = Number(el['f-pct'].value);
          const plan = Max401k2027.calc401kPlan({
            age: Number(el['f-age'].value),
            salary: Number(el['f-sal'].value),
            priorFicaWages: Number(el['f-fica'].value),
            payFreq: Number(el['f-freq'].value),
            employerMatchCapPct: Number(el['f-mcap'].value),
            employerMatchRatePct: Number(el['f-mrate'].value),
            hasTrueUp: el['f-tu'].value === 'yes',
            chosenPct: customPct > 0 ? customPct : null,
          });
          lastPlan = plan;
          document.getElementById('k-lim').textContent = fmt(plan.limits.totalEmployeeLimit);
          document.getElementById('k-pct').textContent = plan.idealPct.toFixed(2) + '%';
          document.getElementById('k-pp').textContent = fmt(plan.idealPerPaycheck);

          const alerts = [];
          if (plan.earlyMaxOutRisk) {
            alerts.push(`<div class="alert alert-danger"><strong>True-Up Trap Alert:</strong> At ${plan.activePct}% deferral, you max out on paycheck #${plan.maxOutPaycheck} of ${plan.payFreq}. Without a plan true-up, you forfeit <strong>${fmt(plan.lostMatchWithoutTrueUp)}</strong> in free employer match! Set your HR portal close to <strong>${plan.idealPct.toFixed(2)}%</strong> instead.</div>`);
          } else {
            alerts.push(`<div class="alert alert-ok"><strong>Match Protected:</strong> Estimated 2027 employer match captured: <strong>${fmt(plan.actualAnnualMatch)}</strong> (Lost match: $0). Tier: ${plan.limits.label}.</div>`);
          }
          if (plan.mandatoryRothCatchUp) {
            alerts.push(`<div class="alert alert-warn"><strong>Mandatory 2027 Roth Catch-Up Triggered:</strong> Prior-year FICA wages exceed $155,000. Your ${fmt(plan.limits.catchUpLimit)} catch-up must be contributed as <strong>Roth (after-tax)</strong>. <a href="/roth-catch-up-155k/">Calculate your exact 2027 tax impact →</a></div>`);
          }
          document.getElementById('h-alerts').innerHTML = alerts.join('');

          const rows = plan.schedule.slice(0, 12).concat(plan.schedule.length > 14 ? [null] : [], plan.schedule.slice(-3));
          const seen = new Set();
          document.getElementById('h-tbody').innerHTML = rows.map(r => {
            if (!r) return '<tr><td colspan="8" style="text-align:center;color:var(--muted);">… middle paychecks included in downloadable CSV …</td></tr>';
            if (seen.has(r.paycheck)) return '';
            seen.add(r.paycheck);
            return `<tr><td class="mono">#${r.paycheck}</td><td class="mono">${fmt(r.grossPay)}</td><td class="mono"><strong>${fmt(r.employeeTotal)}</strong></td><td class="mono">${fmt(r.baseDeferral)}</td><td class="mono">${fmt(r.catchUpDeferral)}</td><td>${r.catchUpType}</td><td class="mono" style="color:${r.employerMatch===0?'var(--danger-fg)':'var(--accent)'}">${fmt(r.employerMatch)}</td><td class="mono">${fmt(r.cumulativeEmployee)}</td></tr>`;
          }).join('');
        }

        ids.forEach(i => el[i].addEventListener('input', render));
        document.getElementById('btn-trap').addEventListener('click', () => { el['f-tu'].value = 'no'; el['f-pct'].value = '35'; render(); });
        document.getElementById('btn-reset').addEventListener('click', () => { el['f-pct'].value = '0'; render(); });
        document.getElementById('btn-csv').addEventListener('click', () => {
          if (!lastPlan) return;
          const head = 'Paycheck,GrossPay,EmployeeTotal,BaseDeferral,CatchUpDeferral,CatchUpTaxType,EmployerMatch,CumulativeEmployee';
          const lines = [head, ...lastPlan.schedule.map(r => [r.paycheck,r.grossPay,r.employeeTotal,r.baseDeferral,r.catchUpDeferral,`"${r.catchUpType}"`,r.employerMatch,r.cumulativeEmployee].join(','))];
          const a = document.createElement('a');
          a.href = URL.createObjectURL(new Blob([lines.join('\\n')], { type: 'text/csv;charset=utf-8' }));
          a.download = '2027-401k-paycheck-schedule.csv';
          a.click();
        });
        render();
      });
      </script>
    """
    ld = [{
        "@context": "https://schema.org", "@type": "WebApplication",
        "name": "2027 401(k) Paycheck, Catch-Up & True-Up Calculator",
        "url": f"{BASE}/", "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }]
    write_page("index.html", layout(
        "2027 401(k) Limit & Paycheck Calculator ($25,500 / $37,250 + True-Up Trap)",
        "Free 2027 401(k) calculator built on IRS Notice 2026-66. Find your exact paycheck percentage for $25,500 / $34,000 / $37,250 limits, avoid match true-up traps, and check the $155,000 Mandatory Roth Catch-Up rule.",
        "/", "home", body, ld_list=ld
    ))


def build_roth_155k() -> None:
    body = """
      <span class="badge badge-warn">SECURE 2.0 Section 603 · Official 2027 Threshold: $155,000</span>
      <h1>2027 Mandatory Roth Catch-Up ($155,000 Rule) Tax &amp; Paycheck Calculator</h1>
      <p class="lead">If your 2026 FICA wages (W-2 Box 3) from your employer exceeded $155,000 and you are age 50 or older in 2027, your $8,500 (or $11,750 for ages 60–63) catch-up contributions must go into a Roth 401(k). Calculate the exact 2027 federal tax increase, per-paycheck take-home impact, and long-term tax-free compounding outcome.</p>

      <div class="bento">
        <section class="card span-7">
          <h2>Calculate Your 2027 Roth Catch-Up Impact</h2>
          <div class="form-grid">
            <div><label for="r-status">2027 Filing Status</label><select id="r-status"><option value="single">Single</option><option value="mfj">Married Filing Jointly</option><option value="hoh">Head of Household</option></select></div>
            <div><label for="r-gross">2027 Household Gross Income ($)</label><input id="r-gross" type="number" step="5000" value="220000" /></div>
            <div><label for="r-age">Age at End of 2027 (50+)</label><input id="r-age" type="number" min="50" max="80" value="61" /></div>
            <div><label for="r-fica">2026 Prior-Year FICA Wages (Box 3, $)</label><input id="r-fica" type="number" step="1000" value="175000" /></div>
            <div><label for="r-yrs">Years Until Retirement Withdrawal</label><input id="r-yrs" type="number" min="1" max="35" value="12" /></div>
            <div><label for="r-ret">Expected Retirement Tax Rate (%)</label><input id="r-ret" type="number" min="10" max="37" value="24" /></div>
          </div>
          <div id="r-alert"></div>
          <div class="kpi-row">
            <div class="kpi"><div class="lbl">2027 Catch-Up Limit</div><div class="val" id="rk-cu">—</div></div>
            <div class="kpi"><div class="lbl">Extra 2027 Tax Bill (Roth vs Pre-Tax)</div><div class="val" id="rk-tax" style="color:var(--danger-fg);">—</div></div>
            <div class="kpi"><div class="lbl">Biweekly Paycheck Cash Drop</div><div class="val" id="rk-pp">—</div></div>
          </div>
          <div class="kpi-row">
            <div class="kpi"><div class="lbl">Roth Tax-Free Value at Retirement</div><div class="val" id="rk-roth" style="color:var(--accent);">—</div></div>
            <div class="kpi"><div class="lbl">Pre-Tax + Taxable Side Fund (After Tax)</div><div class="val" id="rk-pre">—</div></div>
            <div class="kpi"><div class="lbl">Net Roth Advantage (at 7% / yr)</div><div class="val" id="rk-adv">—</div></div>
          </div>
        </section>

        <aside class="card span-5 prose">
          <h2>Key Facts About the $155,000 FICA Rule</h2>
          <ul>
            <li><strong>Which wages count?</strong> Strictly prior-year (2026) <em>FICA / Social Security wages (Form W-2 Box 3)</em> from the <strong>same employer</strong> sponsoring the 401(k) plan—not AGI, not investment income, and not combined spouse income.</li>
            <li><strong>The Job-Switch Exception:</strong> If you start a new job in 2027 (or had $0 FICA wages with that employer in 2026), your prior-year FICA wages with that employer are $0—so you are <em>exempt</em> from the mandatory Roth rule for 2027 at the new employer.</li>
            <li><strong>Self-Employed Exemption:</strong> Sole proprietors and partners with net self-employment earnings (not W-2 FICA wages) are generally outside the W-2 FICA Box 3 trigger for their own Solo 401(k).</li>
            <li><strong>Base $25,500 Stays Flexible:</strong> Even when triggered, your first $25,500 base deferral can still be 100% Pre-Tax to maximize current-year tax deductions.</li>
          </ul>
          <p><a class="btn" href="/">Back to Full 2027 Paycheck Planner →</a></p>
        </aside>
      </div>

      <script>
      window.addEventListener('DOMContentLoaded', () => {
        const ids = ['r-status','r-gross','r-age','r-fica','r-yrs','r-ret'];
        const el = Object.fromEntries(ids.map(i => [i, document.getElementById(i)]));
        const fmt = n => '$' + Number(n).toLocaleString('en-US', { maximumFractionDigits: 0 });
        function render() {
          const res = Max401k2027.calcRothCatchUpImpact({
            filingStatus: el['r-status'].value,
            grossIncome: Number(el['r-gross'].value),
            age: Number(el['r-age'].value),
            priorFicaWages: Number(el['r-fica'].value),
            yearsToRetire: Number(el['r-yrs'].value),
            retirementTaxRatePct: Number(el['r-ret'].value),
            annualReturnPct: 7,
            payFreq: 26,
          });
          document.getElementById('rk-cu').textContent = fmt(res.catchUpAmount);
          document.getElementById('rk-tax').textContent = fmt(res.extra2027TaxBill);
          document.getElementById('rk-pp').textContent = '-' + fmt(res.perPaycheckCashDrop) + ' / check';
          document.getElementById('rk-roth').textContent = fmt(res.rothFutureValueTaxFree);
          document.getElementById('rk-pre').textContent = fmt(res.preTaxCombinedFutureValue);
          const adv = document.getElementById('rk-adv');
          adv.textContent = (res.rothNetAdvantage >= 0 ? '+' : '') + fmt(res.rothNetAdvantage);
          adv.style.color = res.rothNetAdvantage >= 0 ? 'var(--accent)' : 'var(--danger-fg)';
          document.getElementById('r-alert').innerHTML = res.triggered
            ? `<div class="alert alert-warn"><strong>Mandatory Roth Catch-Up Applies:</strong> Because 2026 FICA wages (${fmt(res.priorFicaWages)}) exceed $155,000, your ${fmt(res.catchUpAmount)} catch-up must be Roth at your ${res.marginalRatePercent}% 2027 marginal bracket.</div>`
            : `<div class="alert alert-ok"><strong>Exempt from Mandatory Roth Rule:</strong> Your 2026 FICA wages (${fmt(res.priorFicaWages)}) are at or below $155,000. You may still elect Pre-Tax or Roth catch-up voluntarily.</div>`;
        }
        ids.forEach(i => el[i].addEventListener('input', render));
        render();
      });
      </script>
    """
    write_page("roth-catch-up-155k/index.html", layout(
        "2027 Mandatory Roth Catch-Up ($155,000 Rule) Tax & Paycheck Calculator",
        "Check if the 2027 $155,000 FICA wage threshold forces your 401(k) catch-up ($8,500 or $11,750) into Roth. Compare 2027 extra tax bill vs. long-term tax-free Roth growth.",
        "/roth-catch-up-155k/", "roth", body
    ))


def build_super_60_63() -> None:
    body = """
      <span class="badge">SECURE 2.0 Special Window · 2027 Limit: $11,750 ($37,250 Total)</span>
      <h1>2027 Age 60–63 Super Catch-Up ($11,750) 4-Year Window Optimizer</h1>
      <p class="lead">Workers turning ages 60, 61, 62, or 63 during calendar year 2027 unlock a special $11,750 Super Catch-Up limit ($3,250 above the standard $8,500 catch-up), allowing $37,250 in employee deferrals. Note the age-64 cliff: the limit drops back down at age 64.</p>

      <div class="bento">
        <section class="card span-7">
          <h2>Project Your 4-Year Super Catch-Up Advantage</h2>
          <div class="form-grid">
            <div><label for="s-age">Age Turning in 2027</label><select id="s-age"><option value="60" selected>60 (4 full super years left: 60–63)</option><option value="61">61 (3 super years left: 61–63)</option><option value="62">62 (2 super years left: 62–63)</option><option value="63">63 (1 final super year: 63 only!)</option><option value="64">64 (Reverts to $8,500 standard catch-up)</option></select></div>
            <div><label for="s-rate">Assumed Annual Investment Return (%)</label><input id="s-rate" type="number" min="1" max="12" step="0.5" value="7" /></div>
            <div><label for="s-hold">Years Compounded Until Withdrawal</label><input id="s-hold" type="number" min="1" max="30" value="15" /></div>
            <div><label for="s-sal">2027 Annual Salary ($)</label><input id="s-sal" type="number" step="1000" value="190000" /></div>
          </div>
          <div class="kpi-row">
            <div class="kpi"><div class="lbl">2027 Max Employee Deferral</div><div class="val" id="sk-max">—</div></div>
            <div class="kpi"><div class="lbl">Extra Bonus Space Remaining (60–63)</div><div class="val" id="sk-extra" style="color:var(--accent);">—</div></div>
            <div class="kpi"><div class="lbl">Projected Future Value of Bonus Space</div><div class="val" id="sk-fv">—</div></div>
          </div>
          <div id="sk-note"></div>
        </section>

        <aside class="card span-5 prose">
          <h2>Critical Rules for Ages 60–63 in 2027</h2>
          <ul>
            <li><strong>Calendar-Year Birthday Rule:</strong> Eligibility depends on the age you attain by <strong>December 31, 2027</strong>. If you turn 60 on December 31, 2027, you qualify for the entire $11,750 Super Catch-Up starting January 1, 2027.</li>
            <li><strong>The Age-64 Step-Down:</strong> If you turn 64 at any point in 2027, your catch-up drops back to the standard $8,500 ($34,000 total). Update payroll percentages accordingly so payroll systems don't miscalculate.</li>
            <li><strong>Plan Adoption Check:</strong> Confirm in your HR benefits portal that your employer's plan administrator enabled SECURE 2.0 higher catch-up elections for 2027.</li>
          </ul>
          <p><a class="btn" href="/roth-catch-up-155k/">Check if $155k Roth Rule Applies →</a></p>
        </aside>
      </div>

      <script>
      window.addEventListener('DOMContentLoaded', () => {
        const el = k => document.getElementById(k);
        const fmt = n => '$' + Math.round(n).toLocaleString('en-US');
        function render() {
          const age = Number(el('s-age').value);
          const rate = Number(el('s-rate').value) / 100;
          const hold = Number(el('s-hold').value);
          const sal = Math.max(1, Number(el('s-sal').value));
          const lim = Max401k2027.getAgeCatchUpLimit2027(age);
          const superYears = age >= 60 && age <= 63 ? (64 - age) : 0;
          const bonusPerYr = 3250; // $11,750 - $8,500
          const totalExtra = superYears * bonusPerYr;
          let fv = 0;
          for (let y = 0; y < superYears; y++) fv += bonusPerYr * Math.pow(1 + rate, Math.max(1, hold - y));
          el('sk-max').textContent = fmt(lim.totalEmployeeLimit);
          el('sk-extra').textContent = fmt(totalExtra);
          el('sk-fv').textContent = fmt(fv);
          const pct = ((lim.totalEmployeeLimit / sal) * 100).toFixed(2);
          el('sk-note').innerHTML = superYears > 0
            ? `<div class="alert alert-ok"><strong>2027 Action Target:</strong> Set your 401(k) deferral to approximately <strong>${pct}%</strong> ($${Math.round(lim.totalEmployeeLimit/26).toLocaleString()} biweekly) to capture the full $37,250 limit across ${superYears} remaining super catch-up year(s).</div>`
            : `<div class="alert alert-warn"><strong>Age 64 Step-Down Active:</strong> At age 64, your catch-up reverts from $11,750 to $8,500 ($34,000 total employee deferral, ~${pct}% of salary).</div>`;
        }
        ['s-age','s-rate','s-hold','s-sal'].forEach(k => el(k).addEventListener('input', render));
        render();
      });
      </script>
    """
    write_page("super-catch-up-60-63/index.html", layout(
        "2027 Age 60–63 Super Catch-Up ($11,750 / $37,250) Calculator",
        "Calculate your 2027 SECURE 2.0 Super Catch-Up limit ($11,750 catch-up, $37,250 total) for ages 60–63, project your 4-year compounding bonus, and avoid the age-64 cliff.",
        "/super-catch-up-60-63/", "super", body
    ))


def build_solo_401k() -> None:
    body = """
      <span class="badge">Self-Employed &amp; S-Corp · 2027 Cap: $75,000 / $83,500 / $86,750</span>
      <h1>2027 Solo 401(k) Maximum Contribution Calculator</h1>
      <p class="lead">Calculate your exact 2027 employee + employer profit-sharing Solo 401(k) maximum under IRS Notice 2026-66 ($75,000 base cap, $83,500 age 50+, or $86,750 ages 60–63) for both Schedule C Sole Proprietors / Single-Member LLCs and S-Corporations.</p>

      <div class="bento">
        <section class="card span-7">
          <h2>Compute Your 2027 Solo 401(k) Limit</h2>
          <div class="form-grid">
            <div>
              <label for="o-ent">Business Entity Structure</label>
              <select id="o-ent">
                <option value="sole_prop" selected>Schedule C Sole Proprietor / Single-Member LLC</option>
                <option value="scorp">S-Corp / C-Corp (Using Your W-2 Salary)</option>
              </select>
            </div>
            <div><label for="o-inc">2027 Net Schedule C Profit or S-Corp W-2 Salary ($)</label><input id="o-inc" type="number" min="0" step="5000" value="180000" /></div>
            <div><label for="o-age">Your Age at End of 2027</label><input id="o-age" type="number" min="18" max="85" value="48" /></div>
            <div><label for="o-w2">2027 401(k) Deferral Already Made at Day Job ($)</label><input id="o-w2" type="number" min="0" max="25500" step="500" value="0" /></div>
          </div>

          <div class="kpi-row">
            <div class="kpi"><div class="lbl">Employee Deferral Max</div><div class="val" id="ok-emp">—</div></div>
            <div class="kpi"><div class="lbl">Employer Profit-Sharing Max</div><div class="val" id="ok-er">—</div></div>
            <div class="kpi"><div class="lbl">Total 2027 Solo 401(k) Max</div><div class="val" id="ok-tot" style="color:var(--accent);">—</div></div>
          </div>
          <div id="ok-detail"></div>
        </section>

        <aside class="card span-5 prose">
          <h2>Schedule C vs. S-Corp Math Explained</h2>
          <ul>
            <li><strong>Schedule C (Sole Prop / LLC):</strong> The IRS requires subtracting <em>one-half of your self-employment tax</em> from net Schedule C profit first, then multiplying by an effective <strong>20%</strong> (mathematically equivalent to 25% of net adjusted compensation after the employer contribution).</li>
            <li><strong>S-Corp W-2 Owners:</strong> Employer profit-sharing is simply <strong>25% of your W-2 Box 1 wages</strong> (distributions do not count toward Solo 401(k) compensation).</li>
            <li><strong>Day-Job 401(k) Coordination:</strong> Your $25,500 employee deferral cap is <em>shared</em> across all 401(k) plans in 2027, whereas the 20% / 25% employer profit-sharing bucket is calculated separately per unrelated employer—making a Solo 401(k) hugely powerful for side-business owners!</li>
          </ul>
        </aside>
      </div>

      <script>
      window.addEventListener('DOMContentLoaded', () => {
        const el = k => document.getElementById(k);
        const fmt = n => '$' + Math.round(n).toLocaleString('en-US');
        function render() {
          const r = Max401k2027.calcSolo401k2027({
            entityType: el('o-ent').value,
            netIncome: Number(el('o-inc').value),
            age: Number(el('o-age').value),
            otherW2Deferral: Number(el('o-w2').value),
          });
          el('ok-emp').textContent = fmt(r.employeeMax);
          el('ok-er').textContent = fmt(r.employerMax);
          el('ok-tot').textContent = fmt(r.totalMaxContribution);
          const seLine = r.entityType === 'sole_prop'
            ? `Estimated SE Tax: ${fmt(r.seTax)} (½ SE Deduction: ${fmt(r.halfSeTax)} → Adjusted Net Earnings: ${fmt(r.adjustedNet)}). `
            : `Calculated directly from S-Corp W-2 wages (${fmt(r.netIncome)} × 25% employer cap). `;
          el('ok-detail').innerHTML = `<div class="alert alert-ok"><strong>Breakdown:</strong> ${seLine}Catch-Up Allowed: <strong>${fmt(r.catchUpAllowed)}</strong> (Statutory 2027 ceiling for your age: ${fmt(r.statutoryCeiling)}).</div>`;
        }
        ['o-ent','o-inc','o-age','o-w2'].forEach(k => el(k).addEventListener('input', render));
        render();
      });
      </script>
    """
    write_page("solo-401k-2027/index.html", layout(
        "2027 Solo 401(k) Calculator — $75,000 / $86,750 Self-Employed Limit",
        "Exact 2027 Solo 401(k) contribution calculator for Schedule C sole proprietors and S-Corp owners under the new $75,000 IRS limit ($83,500 age 50+, $86,750 ages 60–63).",
        "/solo-401k-2027/", "solo", body
    ))


def build_tax_brackets() -> None:
    body = """
      <span class="badge">2027 Federal Tax Year · Standard Deductions: $16,600 / $33,200 / $24,925</span>
      <h1>2027 Federal Income Tax Brackets &amp; Marginal vs. Effective Rate Calculator</h1>
      <p class="lead">Simulate your 2027 US federal income tax bill using the inflation-adjusted 2027 brackets and see exactly how much pre-tax 401(k) deferrals ($25,500+) save at your top marginal bracket.</p>

      <div class="bento">
        <section class="card span-7">
          <h2>2027 Tax Bracket Breakdown</h2>
          <div class="form-grid">
            <div><label for="t-st">Filing Status</label><select id="t-st"><option value="single">Single ($16,600 Std. Ded.)</option><option value="mfj">Married Filing Jointly ($33,200 Std. Ded.)</option><option value="hoh">Head of Household ($24,925 Std. Ded.)</option></select></div>
            <div><label for="t-gr">2027 Gross Income ($)</label><input id="t-gr" type="number" step="5000" value="185000" /></div>
            <div><label for="t-pt">Pre-Tax 401(k) / HSA Deductions ($)</label><input id="t-pt" type="number" step="500" value="25500" /></div>
            <div><label for="t-it">Itemized Deductions (0 = Use Standard)</label><input id="t-it" type="number" step="1000" value="0" /></div>
          </div>
          <div class="kpi-row">
            <div class="kpi"><div class="lbl">2027 Estimated Federal Tax</div><div class="val" id="tk-tax">—</div></div>
            <div class="kpi"><div class="lbl">Top Marginal Bracket</div><div class="val" id="tk-m" style="color:var(--accent);">—</div></div>
            <div class="kpi"><div class="lbl">Effective Tax Rate</div><div class="val" id="tk-e">—</div></div>
          </div>
          <table>
            <thead><tr><th>Bracket Rate</th><th>2027 Taxable Income Range</th><th>Your Dollars in Bracket</th><th>Tax Owed</th></tr></thead>
            <tbody id="t-body"></tbody>
          </table>
        </section>

        <aside class="card span-5 prose">
          <h2>How Pre-Tax 401(k) Dollars Cut Your Top Bracket</h2>
          <p>Every dollar contributed to a pre-tax 401(k) comes strictly off the <strong>top</strong> of your income—meaning you save taxes at your <em>marginal</em> rate (e.g., 24%, 32%, or 35%), not your lower effective rate.</p>
          <p>For a Single filer earning $185,000 in 2027, contributing the full <strong>$25,500</strong> pre-tax base limit drops taxable income by $25,500 directly out of the 24% bracket, immediately saving <strong>$6,120</strong> in 2027 federal income tax.</p>
          <p><a class="btn" href="/">Optimize Your 2027 401(k) Paycheck →</a></p>
        </aside>
      </div>

      <script>
      window.addEventListener('DOMContentLoaded', () => {
        const el = k => document.getElementById(k);
        const fmt = n => '$' + Math.round(n).toLocaleString('en-US');
        function render() {
          const r = Max401k2027.calcFederalTax2027({
            filingStatus: el('t-st').value,
            grossIncome: Number(el('t-gr').value),
            preTaxDeductions: Number(el('t-pt').value),
            itemizedDeduction: Number(el('t-it').value),
          });
          el('tk-tax').textContent = fmt(r.totalTax);
          el('tk-m').textContent = r.marginalRatePercent + '%';
          el('tk-e').textContent = r.effectiveRatePercent.toFixed(1) + '%';
          el('t-body').innerHTML = r.breakdown.map(b => `<tr><td><strong>${b.ratePercent}%</strong></td><td class="mono">${fmt(b.from)} – ${b.to ? fmt(b.to) : '∞'}</td><td class="mono">${fmt(b.taxableInBracket)}</td><td class="mono">${fmt(b.taxOwed)}</td></tr>`).join('');
        }
        ['t-st','t-gr','t-pt','t-it'].forEach(k => el(k).addEventListener('input', render));
        render();
      });
      </script>
    """
    write_page("2027-tax-brackets/index.html", layout(
        "2027 Federal Income Tax Brackets & Effective Rate Calculator",
        "Official 2027 federal tax brackets for Single, Married Filing Jointly, and Head of Household ($16,600 / $33,200 / $24,925 standard deductions) with instant bracket breakdown.",
        "/2027-tax-brackets/", "tax", body
    ))


def build_guide_and_trust_pages() -> None:
    guide_body = """
      <span class="badge">Editorial Reference · IRS Notice 2026-66 &amp; SECURE 2.0</span>
      <h1>Complete Plain-English Guide to 2027 401(k) Changes (IRS Notice 2026-66)</h1>
      <p class="lead">Everything W-2 employees, high earners aged 50+, ages 60–63 near-retirees, and self-employed Solo 401(k) owners need to update in their payroll portals before January 1, 2027.</p>
      <article class="card prose">
        <h2>1. Summary of Official 2027 Contribution Increases</h2>
        <p>In November 2026, the IRS released Notice 2026-66 updating cost-of-living adjustments across qualified retirement plans for the 2027 tax year:</p>
        <ul>
          <li><strong>Elective Deferral Limit (401(k), 403(b), Governmental 457, TSP):</strong> Increases from $24,500 (2026) to <strong>$25,500</strong> in 2027 (+$1,000).</li>
          <li><strong>Standard Age 50+ Catch-Up (Ages 50–59 and 64+):</strong> Increases from $8,000 to <strong>$8,500</strong>, raising combined employee deferrals to <strong>$34,000</strong>.</li>
          <li><strong>SECURE 2.0 Super Catch-Up (Ages 60, 61, 62, 63):</strong> Increases from $11,250 to <strong>$11,750</strong>, allowing up to <strong>$37,250</strong> in employee contributions.</li>
          <li><strong>Total Defined Contribution 415(c) Limit:</strong> Increases from $72,000 to <strong>$75,000</strong> (combined employee + employer match + after-tax/profit-sharing, before adding catch-up contributions).</li>
          <li><strong>Mandatory Roth Catch-Up Wage Threshold:</strong> Indexed to <strong>$155,000</strong> in prior-year (2026) FICA wages from the sponsoring employer.</li>
        </ul>

        <h2>2. Avoiding the Employer Match True-Up Trap</h2>
        <p>A surprisingly common error among diligent savers is raising their January 401(k) deferral percentage to 25%–40% to "get money in the market faster." Unless your Summary Plan Description (SPD) explicitly guarantees an annual employer match <strong>true-up</strong>, most plans match only up to a fixed percentage (for example, 4% or 5%) of <em>each individual paycheck</em> where you make a deferral.</p>
        <p>Once your year-to-date employee contributions hit $25,500 (or $34,000 / $37,250), payroll automatically shuts off employee deferrals for the remaining pay periods—causing per-paycheck employer matching to drop to $0. Use our <a href="/">2027 401(k) Paycheck Calculator</a> to find the exact percentage that lands on your final December 2027 paycheck.</p>

        <h2>3. Navigating the $155,000 Mandatory Roth Catch-Up Rule</h2>
        <p>Under Section 603 of SECURE 2.0, employees whose prior-year FICA wages (W-2 Box 3) with the current employer exceeded $155,000 must designate 100% of their catch-up contributions ($8,500 or $11,750) as Roth (after-tax). Three crucial practical details:</p>
        <ul>
          <li><strong>Deemed Roth Elections:</strong> Many major recordkeepers (Fidelity, Vanguard, Empower, Principal) automatically "spill over" contributions above $25,500 into a Roth catch-up bucket for high earners. Verify your election screen in December so you aren't caught off guard by smaller late-year paychecks.</li>
          <li><strong>Employer Plan Must Offer Roth:</strong> If a workplace 401(k) plan does not offer a Roth contribution feature at all, high-earning employees above $155,000 cannot make any catch-up contributions in that plan.</li>
          <li><strong>Why Roth Catch-Ups Are Not Always Bad News:</strong> While you pay marginal tax upfront today, Roth 401(k) funds are exempt from Required Minimum Distributions (RMDs) during your lifetime under SECURE 2.0 and compound 100% tax-free. Model both outcomes in our <a href="/roth-catch-up-155k/">$155k Roth Catch-Up Calculator</a>.</li>
        </ul>

        <h2>4. Year-End Action Checklist (Before Paycheck #1 of 2027)</h2>
        <ul>
          <li>Check your final 2026 pay stub for YTD Social Security / FICA wages (compare against $155,000).</li>
          <li>Confirm in your plan's SPD whether your employer offers an annual match true-up.</li>
          <li>Divide your 2027 target ($25,500, $34,000, or $37,250) by your 2027 salary and update your HR portal percentage before the first January payroll cutoff.</li>
          <li>If you earn freelance or S-Corp income, calculate your separate employer profit-sharing ceiling in our <a href="/solo-401k-2027/">2027 Solo 401(k) Calculator</a>.</li>
        </ul>
      </article>
    """
    write_page("guide-irs-notice-2026-66/index.html", layout(
        "Complete Plain-English Guide to 2027 401(k) Limits (IRS Notice 2026-66)",
        "Plain-English 2027 401(k) guide covering IRS Notice 2026-66 limits ($25,500 / $34,000 / $37,250), the $155,000 Mandatory Roth Catch-Up rule, employer match true-up traps, and Solo 401(k) planning.",
        "/guide-irs-notice-2026-66/", "guide", guide_body, load_calc=False
    ))

    about_body = """
      <h1>About Max401k 2027</h1>
      <article class="card prose">
        <p><strong>Max401k 2027</strong> is an independent, privacy-first educational financial calculator suite built to translate annual IRS retirement plan updates (IRS Notice 2026-66 and SECURE 2.0 provisions) into clear, deterministic payroll schedules.</p>
        <h2>Our Editorial &amp; Engineering Standards</h2>
        <ul>
          <li><strong>Verified Primary Sources:</strong> Every limit, bracket, and FICA wage threshold is checked directly against published IRS notices and statutory SECURE 2.0 formulas before publication.</li>
          <li><strong>Zero Server-Side Data Collection:</strong> All salary, FICA wage, age, and contribution calculations execute 100% locally in your web browser. We never ask for accounts, Social Security numbers, or brokerage logins.</li>
          <li><strong>Open Unit-Tested Formulas:</strong> Our calculation engine is verified via automated unit tests covering edge cases including age 60–63 super catch-up transitions, the age-64 step-down, per-paycheck true-up match loss, and Schedule C self-employment tax deductions.</li>
        </ul>
      </article>
    """
    write_page("about/index.html", layout(
        "About — Max401k 2027", "About Max401k 2027, our IRS Notice 2026-66 calculation methodology, and privacy-first standards.",
        "/about/", "", about_body, load_calc=False
    ))

    contact_body = """
      <h1>Contact Max401k 2027</h1>
      <article class="card prose">
        <p>Have a question about a 2027 IRS formula, spotted a payroll edge case, or want to suggest an additional retirement calculator?</p>
        <ul>
          <li><strong>Email:</strong> <code>qq287523023@icloud.com</code></li>
          <li><strong>Issue Tracker &amp; Formula Verification:</strong> <a href="https://github.com/287523023qq-hue/max401k-2027/issues" target="_blank" rel="noopener">GitHub Issues (max401k-2027)</a></li>
        </ul>
        <p>Please note that we can only answer general technical questions about our calculators and cannot provide individualized tax, legal, or investment advice.</p>
      </article>
    """
    write_page("contact/index.html", layout(
        "Contact — Max401k 2027", "Contact Max401k 2027 for calculator feedback or formula questions.",
        "/contact/", "", contact_body, load_calc=False
    ))

    privacy_body = """
      <h1>Privacy Policy</h1>
      <p class="lead">Effective Date: December 18, 2026</p>
      <article class="card prose">
        <h2>1. Local-Only Calculator Processing</h2>
        <p>All financial inputs entered into Max401k 2027 calculators (including age, salary, FICA wages, filing status, and contribution rates) are processed strictly inside your browser using client-side JavaScript. We do not transmit, store, sell, or log your calculator inputs on our servers.</p>
        <h2>2. Advertising, Google AdSense, Cookies &amp; Web Beacons</h2>
        <p>To keep these calculators free, this website may display advertisements served by third-party advertising partners, including <strong>Google AdSense</strong>. Third-party vendors, including Google, use cookies, web beacons, IP addresses, and similar browser identifiers to serve ads based on your prior visits to this website or other websites across the internet.</p>
        <ul>
          <li>Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this site and/or other sites on the Internet.</li>
          <li>You may opt out of personalized advertising at any time by visiting <a href="https://adssettings.google.com/" target="_blank" rel="noopener">Google Ads Settings</a> or <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener">www.aboutads.info</a>.</li>
          <li>To learn more about how Google uses information from sites that use its services, visit <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener">How Google uses data when you use our partners' sites or apps</a>.</li>
        </ul>
        <h2>3. EEA, UK &amp; Regional Consent</h2>
        <p>Where required by applicable privacy laws (including GDPR in the EEA and UK), we seek user consent via a Google-certified Consent Management Platform (CMP) before enabling personalized advertising cookies.</p>
        <h2>4. Children's Privacy</h2>
        <p>Max401k 2027 is an adult personal-finance educational resource and is not directed to children under 13.</p>
        <h2>5. Contact</h2>
        <p>Privacy questions may be sent to <code>qq287523023@icloud.com</code>.</p>
      </article>
    """
    write_page("privacy/index.html", layout(
        "Privacy Policy — Max401k 2027", "Privacy Policy for Max401k 2027, including Google AdSense cookie and third-party vendor disclosures.",
        "/privacy/", "", privacy_body, load_calc=False
    ))

    disclaimer_body = """
      <h1>Financial &amp; Tax Educational Disclaimer</h1>
      <article class="card prose">
        <p><strong>Not Tax, Legal, or Investment Advice:</strong> Max401k 2027 provides independent, free educational calculators and informational guides based on published IRS guidance (including IRS Notice 2026-66 and SECURE 2.0 provisions) for general planning purposes only.</p>
        <p>Individual workplace retirement plans vary in employer matching rules, true-up provisions, highly compensated employee (HCE) testing, state income tax treatment, and Roth catch-up administrative deadlines. Always verify your plan's official Summary Plan Description (SPD) and consult a qualified Certified Public Accountant (CPA), Enrolled Agent, or fiduciary financial advisor before making final tax or retirement elections.</p>
        <p>Max401k 2027 is not affiliated with the Internal Revenue Service (IRS), the U.S. Department of the Treasury, or any brokerage or payroll provider.</p>
      </article>
    """
    write_page("disclaimer/index.html", layout(
        "Financial & Tax Disclaimer — Max401k 2027", "Educational disclaimer for Max401k 2027 retirement and tax calculators.",
        "/disclaimer/", "", disclaimer_body, load_calc=False
    ))


def build_extra_high_cpc_tools() -> None:
    # 1. 2027 Roth IRA Phase-Out & Backdoor Pro-Rata Calculator
    ira_body = """
      <span class="badge">2027 IRA Limit: $7,500 ($8,600 Age 50+) · Phase-Out: $158k–$173k / $250k–$260k</span>
      <h1>2027 Roth IRA Income Limit &amp; Backdoor Roth Pro-Rata Calculator</h1>
      <p class="lead">Check your exact 2027 direct Roth IRA eligibility under the updated IRS MAGI phase-out ranges ($158,000–$173,000 Single/HoH; $250,000–$260,000 Married Filing Jointly) and calculate any IRS Form 8606 Pro-Rata tax trap before executing a Backdoor Roth conversion.</p>
      <div class="bento">
        <section class="card span-7">
          <h2>Check Your 2027 Roth IRA &amp; Pro-Rata Exposure</h2>
          <div class="form-grid">
            <div><label for="i-st">2027 Filing Status</label><select id="i-st"><option value="single">Single / Head of Household ($158k–$173k)</option><option value="mfj">Married Filing Jointly ($250k–$260k)</option><option value="mfs">Married Filing Separately ($0–$10k)</option></select></div>
            <div><label for="i-magi">2027 Estimated MAGI ($)</label><input id="i-magi" type="number" step="1000" value="185000" /></div>
            <div><label for="i-age">Age at End of 2027</label><input id="i-age" type="number" min="18" max="85" value="42" /></div>
            <div><label for="i-pre">Existing Pre-Tax Traditional / Rollover / SEP IRA Balance ($)</label><input id="i-pre" type="number" min="0" step="1000" value="0" /></div>
          </div>
          <div id="i-alert"></div>
          <div class="kpi-row">
            <div class="kpi"><div class="lbl">2027 Max IRA Limit</div><div class="val" id="ik-max">—</div></div>
            <div class="kpi"><div class="lbl">Direct Roth IRA Allowed</div><div class="val" id="ik-dir" style="color:var(--accent);">—</div></div>
            <div class="kpi"><div class="lbl">Backdoor Pro-Rata Taxable %</div><div class="val" id="ik-pr">—</div></div>
          </div>
        </section>
        <aside class="card span-5 prose">
          <h2>How to Avoid the Form 8606 Pro-Rata Trap</h2>
          <ul>
            <li><strong>The $0 Pre-Tax IRA Rule:</strong> The IRS aggregates <em>all</em> Traditional, Rollover, SEP, and SIMPLE IRA balances on December 31 of the conversion year (your workplace 401(k) does <strong>not</strong> count).</li>
            <li><strong>Clean Fix — Reverse Rollover:</strong> If you hold an old Rollover IRA, check whether your current employer 401(k) accepts incoming IRA rollovers ("reverse rollover") before December 31, 2027 to zero out your pre-tax IRA balance and unlock a tax-free Backdoor Roth.</li>
            <li><strong>2027 Catch-Up Increase:</strong> The IRA age 50+ catch-up rises to <strong>$1,100</strong> in 2027, making the combined age 50+ IRA cap <strong>$8,600</strong>.</li>
          </ul>
        </aside>
      </div>
      <script>
      window.addEventListener('DOMContentLoaded', () => {
        const el = k => document.getElementById(k);
        const fmt = n => '$' + Math.round(n).toLocaleString('en-US');
        function render() {
          const r = Max401k2027.calcRothIra2027({
            filingStatus: el('i-st').value, magi: Number(el('i-magi').value),
            age: Number(el('i-age').value), existingPreTaxIraBalance: Number(el('i-pre').value), marginalTaxRatePct: 24,
          });
          el('ik-max').textContent = fmt(r.maxContribution);
          el('ik-dir').textContent = fmt(r.directAllowed);
          el('ik-pr').textContent = r.taxableConversionPct.toFixed(1) + '%';
          if (r.directAllowed === r.maxContribution) {
            el('i-alert').innerHTML = `<div class="alert alert-ok"><strong>Full Direct Roth IRA Eligible:</strong> Your MAGI (${fmt(r.magi)}) is below the ${fmt(r.phaseOutStart)} phase-out start. You can contribute the full ${fmt(r.maxContribution)} directly.</div>`;
          } else if (r.proRataClean) {
            el('i-alert').innerHTML = `<div class="alert alert-ok"><strong>Clean Backdoor Roth Eligible:</strong> Direct limit is ${fmt(r.directAllowed)}, and with $0 existing pre-tax IRA balances, a ${fmt(r.maxContribution)} Backdoor Roth conversion has <strong>0% Pro-Rata tax drag</strong>.</div>`;
          } else {
            el('i-alert').innerHTML = `<div class="alert alert-danger"><strong>Form 8606 Pro-Rata Warning:</strong> With ${fmt(r.existingPreTaxIraBalance)} in existing pre-tax IRAs, <strong>${r.taxableConversionPct.toFixed(1)}%</strong> (${fmt(r.taxableConversionDollars)}) of a ${fmt(r.maxContribution)} Backdoor Roth conversion will be taxable (~${fmt(r.estimatedProRataTax)} at 24%). Consider a reverse rollover into your 401(k) first.</div>`;
          }
        }
        ['i-st','i-magi','i-age','i-pre'].forEach(k => el(k).addEventListener('input', render));
        render();
      });
      </script>
    """
    write_page("roth-ira-backdoor-2027/index.html", layout(
        "2027 Roth IRA Phase-Out ($158k–$173k / $250k–$260k) & Backdoor Pro-Rata Calculator",
        "Check 2027 Roth IRA income limits ($7,500 / $8,600 age 50+) and calculate IRS Form 8606 Backdoor Roth Pro-Rata tax exposure instantly.",
        "/roth-ira-backdoor-2027/", "ira", ira_body
    ))

    # 2. 2027 HSA Calculator (IRS Rev. Proc. 2026-24)
    hsa_body = """
      <span class="badge">IRS Rev. Proc. 2026-24 · 2027 HSA Limits: $4,500 Individual / $9,000 Family</span>
      <h1>2027 HSA Contribution Limit &amp; Triple-Tax Savings Calculator</h1>
      <p class="lead">Calculate your exact remaining 2027 Health Savings Account (HSA) contribution room after employer seed money, plus the extra 7.65% FICA payroll tax bonus you capture by contributing through workplace Section 125 payroll deductions.</p>
      <div class="bento">
        <section class="card span-7">
          <h2>Calculate Your 2027 HSA Room &amp; Tax Savings</h2>
          <div class="form-grid">
            <div><label for="h-cov">2027 HDHP Coverage Tier</label><select id="h-cov"><option value="family" selected>Family HDHP ($9,000 base)</option><option value="individual">Self-Only / Individual ($4,500 base)</option></select></div>
            <div><label for="h-age">Age at End of 2027 (55+ adds $1,000)</label><input id="h-age" type="number" min="18" max="85" value="46" /></div>
            <div><label for="h-emp">Employer 2027 HSA Contribution ($)</label><input id="h-emp" type="number" min="0" step="100" value="1000" /></div>
            <div><label for="h-fed">Federal Marginal Tax Bracket (%)</label><input id="h-fed" type="number" min="10" max="37" value="24" /></div>
            <div><label for="h-st">State Tax Rate (% — 0 if CA/NJ/No-Tax)</label><input id="h-st" type="number" min="0" max="13" step="0.5" value="5" /></div>
            <div><label for="h-pay">Contributed via Workplace Payroll (Saves 7.65% FICA)?</label><select id="h-pay"><option value="yes" selected>Yes (Payroll Cafeteria Plan)</option><option value="no">No (Direct Bank Deposit)</option></select></div>
          </div>
          <div class="kpi-row">
            <div class="kpi"><div class="lbl">Your Max 2027 Contribution</div><div class="val" id="hk-you" style="color:var(--accent);">—</div></div>
            <div class="kpi"><div class="lbl">Immediate 2027 Tax Saved</div><div class="val" id="hk-tax">—</div></div>
            <div class="kpi"><div class="lbl">20-Yr Tax-Free Value (7%)</div><div class="val" id="hk-fv">—</div></div>
          </div>
          <div id="hk-msg"></div>
        </section>
        <aside class="card span-5 prose">
          <h2>2027 HSA Rules You Must Watch</h2>
          <ul>
            <li><strong>Employer Dollars Count Against Your Cap:</strong> Unlike a 401(k) match, employer HSA contributions reduce your personal contribution ceiling dollar-for-dollar. Contributing over $4,500 / $9,000 triggers a 6% annual IRS excess penalty.</li>
            <li><strong>Age 55+ Catch-Up ($1,000):</strong> Each spouse aged 55+ on a family HDHP can contribute an extra $1,000, but each catch-up must go into that spouse's <em>own</em> separate HSA account.</li>
            <li><strong>Medicare Cutoff:</strong> Stop HSA contributions 6 months prior to enrolling in Medicare Part A if delaying past age 65 (due to retroactive Part A coverage).</li>
          </ul>
        </aside>
      </div>
      <script>
      window.addEventListener('DOMContentLoaded', () => {
        const el = k => document.getElementById(k);
        const fmt = n => '$' + Math.round(n).toLocaleString('en-US');
        function render() {
          const r = Max401k2027.calcHsa2027({
            coverage: el('h-cov').value, age: Number(el('h-age').value),
            employerContribution: Number(el('h-emp').value), marginalFedPct: Number(el('h-fed').value),
            stateTaxPct: Number(el('h-st').value), viaPayrollFica: el('h-pay').value === 'yes', yearsInvested: 20, annualReturnPct: 7,
          });
          el('hk-you').textContent = fmt(r.yourMaxContribution);
          el('hk-tax').textContent = fmt(r.immediateTaxSaved);
          el('hk-fv').textContent = fmt(r.futureValueTaxFree);
          el('hk-msg').innerHTML = `<div class="alert alert-ok"><strong>2027 Statutory Cap:</strong> ${fmt(r.totalCap)} total (${fmt(r.baseCap)} base + ${fmt(r.catchUp)} age 55+ catch-up). After ${fmt(r.employerContribution)} employer funding, set biweekly payroll HSA deduction to <strong>${fmt(r.yourMaxContribution / 26)} / paycheck</strong> (includes ${fmt(r.ficaBonusSaved)} FICA tax bonus).</div>`;
        }
        ['h-cov','h-age','h-emp','h-fed','h-st','h-pay'].forEach(k => el(k).addEventListener('input', render));
        render();
      });
      </script>
    """
    write_page("hsa-2027/index.html", layout(
        "2027 HSA Contribution Limit ($4,500 / $9,000 / $10,000) & Tax Savings Calculator",
        "Official IRS Rev. Proc. 2026-24 HSA calculator for 2027. Subtract employer contributions, compute payroll FICA 7.65% savings, and project 20-year tax-free growth.",
        "/hsa-2027/", "hsa", hsa_body
    ))

    # 3. 2027 Combined 403(b)/401(k) + Governmental 457(b) Double-Dip Calculator
    dd_body = """
      <span class="badge">Physicians, Faculty &amp; Public Employees · Up to $74,500 Employee Deferral in 2027</span>
      <h1>2027 Combined 403(b) / 401(k) + Governmental 457(b) Double-Dip Calculator</h1>
      <p class="lead">Unlike 401(k) and 403(b) plans—which share a single $25,500 IRS ceiling—an eligible <strong>457(b) deferred compensation plan has its own completely separate $25,500 limit</strong> in 2027. Eligible hospital, university, and government workers can legally defer up to <strong>$51,000</strong> (under 50), <strong>$68,000</strong> (50+), or <strong>$74,500</strong> (ages 60–63) in employee payroll deferrals alone.</p>
      <div class="bento">
        <section class="card span-7">
          <h2>Compute Your 2027 Double-Dip Limit &amp; Tax Reduction</h2>
          <div class="form-grid">
            <div><label for="d-age">Your Age at End of 2027</label><input id="d-age" type="number" min="22" max="80" value="54" /></div>
            <div><label for="d-sal">2027 Annual Compensation ($)</label><input id="d-sal" type="number" step="5000" value="240000" /></div>
            <div><label for="d-tax">Combined Federal + State Marginal Rate (%)</label><input id="d-tax" type="number" min="10" max="50" value="35" /></div>
          </div>
          <div class="kpi-row">
            <div class="kpi"><div class="lbl">403(b) / 401(k) Limit</div><div class="val" id="dk-a">—</div></div>
            <div class="kpi"><div class="lbl">Separate 457(b) Limit</div><div class="val" id="dk-b">—</div></div>
            <div class="kpi"><div class="lbl">Combined 2027 Max</div><div class="val" id="dk-tot" style="color:var(--accent);">—</div></div>
          </div>
          <div id="dk-out"></div>
        </section>
        <aside class="card span-5 prose">
          <h2>Governmental vs. Non-Governmental 457(b) Warning</h2>
          <ul>
            <li><strong>Governmental 457(b) (Public Universities / State &amp; City Agencies):</strong> Held in trust for your benefit, eligible for age 50+ ($8,500) and age 60–63 ($11,750) catch-ups, and withdrawable <strong>penalty-free at any age</strong> upon separation from service.</li>
            <li><strong>Non-Governmental 457(b) (Private Non-Profit Hospitals):</strong> Technically remains an employer asset subject to general creditors until distributed, does <em>not</em> offer standard age-50+ catch-up (only special 3-year pre-retirement catch-up), and often forces fixed distribution elections upon leaving the job. Always verify your plan's SPD!</li>
          </ul>
        </aside>
      </div>
      <script>
      window.addEventListener('DOMContentLoaded', () => {
        const el = k => document.getElementById(k);
        const fmt = n => '$' + Math.round(n).toLocaleString('en-US');
        function render() {
          const r = Max401k2027.calc403b457b2027({ age: Number(el('d-age').value), salary: Number(el('d-sal').value), marginalTaxPct: Number(el('d-tax').value) });
          el('dk-a').textContent = fmt(r.plan403bMax);
          el('dk-b').textContent = fmt(r.plan457bMax);
          el('dk-tot').textContent = fmt(r.combinedMax);
          el('dk-out').innerHTML = `<div class="alert alert-ok"><strong>2027 Double-Dip Impact (${r.tierLabel}):</strong> Maxing both plans defers <strong>${fmt(r.effectiveCombined)}</strong> (${r.pctOfSalary}% of pay), cutting your 2027 taxable income and saving an estimated <strong>${fmt(r.estimatedTaxSaved)}</strong> in combined marginal taxes!</div>`;
        }
        ['d-age','d-sal','d-tax'].forEach(k => el(k).addEventListener('input', render));
        render();
      });
      </script>
    """
    write_page("403b-457b-double-dip-2027/index.html", layout(
        "2027 Combined 403(b) + 457(b) Double-Dip Calculator ($51,000 / $68,000 / $74,500)",
        "Calculate your 2027 combined 403(b)/401(k) and governmental 457(b) double-dip retirement limit ($51,000 under 50, $68,000 age 50+, $74,500 ages 60–63).",
        "/403b-457b-double-dip-2027/", "dd", dd_body
    ))


def build_seo_files() -> None:
    (PUBLIC / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY + "\n", encoding="utf-8")
    (PUBLIC / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    slugs = [
        "/", "/roth-catch-up-155k/", "/super-catch-up-60-63/", "/solo-401k-2027/",
        "/roth-ira-backdoor-2027/", "/hsa-2027/", "/403b-457b-double-dip-2027/",
        "/2027-tax-brackets/", "/guide-irs-notice-2026-66/", "/about/", "/contact/", "/privacy/", "/disclaimer/",
    ]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for s in slugs:
        pr = "1.0" if s in ("/", "/roth-catch-up-155k/", "/super-catch-up-60-63/", "/solo-401k-2027/", "/roth-ira-backdoor-2027/", "/hsa-2027/", "/403b-457b-double-dip-2027/") else "0.7"
        sm.append(f"  <url><loc>{BASE}{s}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>")
    sm.append("</urlset>\n")
    (PUBLIC / "sitemap.xml").write_text("\n".join(sm), encoding="utf-8")

    llms = f"""# Max401k 2027 — Official IRS Notice 2026-66 & Rev. Proc. 2026-24 Calculators

> Privacy-first, deterministic calculators for 2027 US retirement & tax limits: 401(k) ($25,500 / $34,000 / $37,250), $155k Mandatory Roth Catch-Up, Solo 401(k) ($75,000 / $86,750), Roth IRA ($7,500 / $8,600), HSA ($4,500 / $9,000), and 403(b)+457(b) Double-Dip ($74,500).

## Tools & Guides
- [2027 401(k) Paycheck & Match True-Up Calculator]({BASE}/)
- [2027 Mandatory $155k Roth Catch-Up Tax Impact Calculator]({BASE}/roth-catch-up-155k/)
- [2027 Age 60–63 Super Catch-Up ($11,750) Optimizer]({BASE}/super-catch-up-60-63/)
- [2027 Solo 401(k) Self-Employed Calculator ($75,000 / $86,750)]({BASE}/solo-401k-2027/)
- [2027 Roth IRA Phase-Out & Backdoor Pro-Rata Calculator]({BASE}/roth-ira-backdoor-2027/)
- [2027 HSA Triple-Tax Calculator ($4,500 / $9,000)]({BASE}/hsa-2027/)
- [2027 Combined 403(b) + 457(b) Double-Dip Calculator ($74,500)]({BASE}/403b-457b-double-dip-2027/)
- [2027 Federal Income Tax Brackets Calculator]({BASE}/2027-tax-brackets/)
- [Plain-English Guide to IRS Notice 2026-66]({BASE}/guide-irs-notice-2026-66/)
"""
    (PUBLIC / "llms.txt").write_text(llms, encoding="utf-8")


if __name__ == "__main__":
    build_home()
    build_roth_155k()
    build_super_60_63()
    build_solo_401k()
    build_tax_brackets()
    build_extra_high_cpc_tools()
    build_guide_and_trust_pages()
    build_seo_files()
    print("BUILD_MAX401K_2027_OK")
