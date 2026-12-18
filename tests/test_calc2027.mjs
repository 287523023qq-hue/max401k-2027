import assert from "node:assert/strict";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const eng = require("../public/calc2027.js");

// 1. Official IRS Notice 2026-66 age tier limits
assert.equal(eng.getAgeCatchUpLimit2027(49).totalEmployeeLimit, 25500);
assert.equal(eng.getAgeCatchUpLimit2027(50).totalEmployeeLimit, 34000);
assert.equal(eng.getAgeCatchUpLimit2027(59).totalEmployeeLimit, 34000);
assert.equal(eng.getAgeCatchUpLimit2027(60).totalEmployeeLimit, 37250);
assert.equal(eng.getAgeCatchUpLimit2027(63).totalEmployeeLimit, 37250);
assert.equal(eng.getAgeCatchUpLimit2027(64).totalEmployeeLimit, 34000);

// 2. Mandatory $155,000 Roth Catch-Up threshold cliff
const below = eng.calc401kPlan({ age: 55, salary: 160000, priorFicaWages: 155000 });
assert.equal(below.mandatoryRothCatchUp, false);
const above = eng.calc401kPlan({ age: 55, salary: 180000, priorFicaWages: 155001 });
assert.equal(above.mandatoryRothCatchUp, true);

// 3. Employer match True-Up Trap detection (front-loading 35% on $200k salary maxes early without true-up)
const frontload = eng.calc401kPlan({
  age: 40,
  salary: 200000,
  priorFicaWages: 200000,
  payFreq: 26,
  employerMatchRatePct: 100,
  employerMatchCapPct: 4,
  hasTrueUp: false,
  chosenPct: 35,
});
assert.equal(frontload.earlyMaxOutRisk, true);
assert.ok(frontload.maxOutPaycheck < 26, "Expected early max-out before paycheck 26");
assert.ok(frontload.lostMatchWithoutTrueUp > 4000, "Expected significant forfeited match without true-up");

// Ideal even percentage loses $0 employer match
const ideal = eng.calc401kPlan({
  age: 40,
  salary: 200000,
  priorFicaWages: 200000,
  payFreq: 26,
  employerMatchRatePct: 100,
  employerMatchCapPct: 4,
  hasTrueUp: false,
});
assert.equal(ideal.lostMatchWithoutTrueUp, 0);
assert.equal(ideal.totalContributed, 25500);

// 4. Mandatory Roth Catch-Up 2027 tax impact math
const rothImpact = eng.calcRothCatchUpImpact({
  filingStatus: "single",
  grossIncome: 220000,
  age: 61,
  priorFicaWages: 190000,
  payFreq: 26,
});
assert.equal(rothImpact.triggered, true);
assert.equal(rothImpact.catchUpAmount, 11750);
assert.ok(rothImpact.extra2027TaxBill > 2500, "Expected realistic 2027 tax delta on $11,750 super catch-up");

// 5. Solo 401(k) 2027 caps ($75,000 base / $86,750 age 60-63)
const soloHigh = eng.calcSolo401k2027({ entityType: "scorp", netIncome: 250000, age: 62 });
assert.equal(soloHigh.employeeMax, 25500);
assert.equal(soloHigh.employerMax, 49500); // capped so 25500 + 49500 = 75000
assert.equal(soloHigh.catchUpAllowed, 11750);
assert.equal(soloHigh.totalMaxContribution, 86750);

const soloProp = eng.calcSolo401k2027({ entityType: "sole_prop", netIncome: 150000, age: 45 });
assert.equal(soloProp.employeeMax, 25500);
assert.ok(soloProp.employerMax > 27000 && soloProp.employerMax < 29000);

// 6. 2027 Federal Tax Brackets sanity check (Single $16,600 std ded + 10% up to $12,800)
const tax1 = eng.calcFederalTax2027({ filingStatus: "single", grossIncome: 29400, preTaxDeductions: 0 });
assert.equal(tax1.taxableIncome, 12800);
assert.equal(tax1.totalTax, 1280);
assert.equal(tax1.marginalRatePercent, 10);

// 7. 2027 Roth IRA Phase-Out ($158k-$173k Single, $7,500 / $8,600) & Pro-Rata Rule
const rothFull = eng.calcRothIra2027({ filingStatus: "single", magi: 158000, age: 40 });
assert.equal(rothFull.directAllowed, 7500);
const rothOut = eng.calcRothIra2027({ filingStatus: "mfj", magi: 265000, age: 52, existingPreTaxIraBalance: 91400 });
assert.equal(rothOut.directAllowed, 0);
assert.equal(rothOut.maxContribution, 8600);
assert.ok(rothOut.taxableConversionPct > 90, "Expected >90% pro-rata taxable ratio with $91.4k existing IRA");

// 8. 2027 HSA (Rev. Proc. 2026-24: $4,500 / $9,000 + $1,000 age 55+)
const hsaFam55 = eng.calcHsa2027({ coverage: "family", age: 55, employerContribution: 1000 });
assert.equal(hsaFam55.totalCap, 10000);
assert.equal(hsaFam55.yourMaxContribution, 9000);

// 9. 2027 403(b) + Governmental 457(b) Double-Dip ($74,500 ages 60-63!)
const dd61 = eng.calc403b457b2027({ age: 61, salary: 260000, marginalTaxPct: 32 });
assert.equal(dd61.combinedMax, 74500);

console.log("ALL_MAX401K_2027_TESTS_PASSED");
