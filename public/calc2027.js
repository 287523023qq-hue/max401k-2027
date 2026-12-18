/**
 * Max401k 2027 — Deterministic IRS Notice 2026-66 & 2027 Federal Tax Calculation Engine
 *
 * Official 2027 Tax Year Figures (IRS Notice 2026-66 & 2027 Inflation Adjustments):
 * - 401(k)/403(b)/457 Base Elective Deferral Limit: $25,500 (up from $24,500 in 2026)
 * - Age 50–59 & 64+ Standard Catch-Up Limit: $8,500 (total $34,000)
 * - Age 60–63 SECURE 2.0 Super Catch-Up Limit: $11,750 (total $37,250)
 * - Total Defined Contribution (415(c)) Base Limit: $75,000 (+ catch-up => $83,500 / $86,750)
 * - Mandatory Roth Catch-Up Prior-Year (2026) FICA Wage Threshold: $155,000
 * - 2027 Standard Deductions: Single $16,600 | MFJ $33,200 | HoH $24,925
 */

(function (global) {
  const IRS_2027 = {
    baseDeferral: 25500,
    catchUp50: 8500,
    superCatchUp60to63: 11750,
    totalDefinedContribBase: 75000,
    rothCatchUpFicaThreshold: 155000,
    ssWageBaseEstimate2027: 184500,
    iraBase: 7500,
    iraCatchUp50: 1100,
    rothIraPhaseOut: {
      single: { start: 158000, end: 173000 },
      hoh: { start: 158000, end: 173000 },
      mfj: { start: 250000, end: 260000 },
      mfs: { start: 0, end: 10000 },
    },
    hsaIndividual: 4500,
    hsaFamily: 9000,
    hsaCatchUp55: 1000,
    standardDeduction: {
      single: 16600,
      mfj: 33200,
      hoh: 24925,
    },
    brackets: {
      single: [
        { max: 12800, rate: 0.10 },
        { max: 52025, rate: 0.12 },
        { max: 109125, rate: 0.22 },
        { max: 208325, rate: 0.24 },
        { max: 264550, rate: 0.32 },
        { max: 661375, rate: 0.35 },
        { max: Infinity, rate: 0.37 },
      ],
      mfj: [
        { max: 25600, rate: 0.10 },
        { max: 104050, rate: 0.12 },
        { max: 218250, rate: 0.22 },
        { max: 416650, rate: 0.24 },
        { max: 529100, rate: 0.32 },
        { max: 793650, rate: 0.35 },
        { max: Infinity, rate: 0.37 },
      ],
      hoh: [
        { max: 18250, rate: 0.10 },
        { max: 69700, rate: 0.12 },
        { max: 109125, rate: 0.22 },
        { max: 208300, rate: 0.24 },
        { max: 264550, rate: 0.32 },
        { max: 661350, rate: 0.35 },
        { max: Infinity, rate: 0.37 },
      ],
    },
  };

  function r2(n) {
    return Math.round((Number(n) + Number.EPSILON) * 100) / 100;
  }

  function getAgeCatchUpLimit2027(age) {
    const a = Math.floor(Number(age) || 0);
    if (a >= 60 && a <= 63) {
      return {
        tier: "super_60_63",
        label: "SECURE 2.0 Super Catch-Up (Ages 60–63)",
        baseLimit: IRS_2027.baseDeferral,
        catchUpLimit: IRS_2027.superCatchUp60to63,
        totalEmployeeLimit: IRS_2027.baseDeferral + IRS_2027.superCatchUp60to63,
        totalPlanLimit: IRS_2027.totalDefinedContribBase + IRS_2027.superCatchUp60to63,
      };
    }
    if (a >= 50) {
      return {
        tier: "standard_50_plus",
        label: "Age 50+ Standard Catch-Up (Ages 50–59 & 64+)",
        baseLimit: IRS_2027.baseDeferral,
        catchUpLimit: IRS_2027.catchUp50,
        totalEmployeeLimit: IRS_2027.baseDeferral + IRS_2027.catchUp50,
        totalPlanLimit: IRS_2027.totalDefinedContribBase + IRS_2027.catchUp50,
      };
    }
    return {
      tier: "under_50",
      label: "Standard Limit (Under Age 50)",
      baseLimit: IRS_2027.baseDeferral,
      catchUpLimit: 0,
      totalEmployeeLimit: IRS_2027.baseDeferral,
      totalPlanLimit: IRS_2027.totalDefinedContribBase,
    };
  }

  function calcFederalTax2027({ filingStatus = "single", grossIncome = 160000, preTaxDeductions = 25500, itemizedDeduction = 0 } = {}) {
    const status = IRS_2027.brackets[filingStatus] ? filingStatus : "single";
    const gross = Math.max(0, Number(grossIncome) || 0);
    const preTax = Math.max(0, Number(preTaxDeductions) || 0);
    const stdDed = IRS_2027.standardDeduction[status];
    const deductionUsed = Math.max(stdDed, Math.max(0, Number(itemizedDeduction) || 0));
    const agi = Math.max(0, gross - preTax);
    const taxableIncome = Math.max(0, agi - deductionUsed);

    let prevCap = 0;
    let totalTax = 0;
    let marginalRate = 0.10;
    const breakdown = [];

    for (const b of IRS_2027.brackets[status]) {
      const upper = b.max;
      const inBracket = Math.max(0, Math.min(taxableIncome, upper) - prevCap);
      const taxForBracket = r2(inBracket * b.rate);
      if (taxableIncome > prevCap) {
        marginalRate = b.rate;
      }
      breakdown.push({
        ratePercent: Math.round(b.rate * 100),
        from: prevCap,
        to: Number.isFinite(upper) ? upper : null,
        taxableInBracket: r2(inBracket),
        taxOwed: taxForBracket,
      });
      totalTax = r2(totalTax + taxForBracket);
      prevCap = upper;
    }

    return {
      filingStatus: status,
      grossIncome: r2(gross),
      preTaxDeductions: r2(preTax),
      agi: r2(agi),
      standardDeduction: stdDed,
      deductionUsed: r2(deductionUsed),
      taxableIncome: r2(taxableIncome),
      totalTax: r2(totalTax),
      marginalRatePercent: Math.round(marginalRate * 100),
      effectiveRatePercent: gross > 0 ? r2((totalTax / gross) * 100) : 0,
      breakdown,
    };
  }

  /**
   * 2027 401(k) Paycheck Optimizer + Employer Match True-Up Trap Detector + Mandatory $155k Roth Catch-Up Flag
   */
  function calc401kPlan({
    age = 55,
    salary = 185000,
    priorFicaWages = 175000,
    payFreq = 26,
    employerMatchRatePct = 100,
    employerMatchCapPct = 4,
    hasTrueUp = false,
    chosenPct = null,
  } = {}) {
    const limits = getAgeCatchUpLimit2027(age);
    const sal = Math.max(1, Number(salary) || 1);
    const periods = [12, 24, 26, 52].includes(Number(payFreq)) ? Number(payFreq) : 26;
    const payPerPeriod = sal / periods;
    const priorFica = Math.max(0, Number(priorFicaWages) || 0);
    const mandatoryRothCatchUp = limits.catchUpLimit > 0 && priorFica > IRS_2027.rothCatchUpFicaThreshold;

    const idealPerPaycheck = r2(limits.totalEmployeeLimit / periods);
    const idealPct = r2((limits.totalEmployeeLimit / sal) * 100);
    const activePct = chosenPct !== null && Number(chosenPct) > 0 ? Number(chosenPct) : idealPct;

    const matchRate = Math.max(0, Math.min(200, Number(employerMatchRatePct) || 0)) / 100;
    const matchCap = Math.max(0, Math.min(25, Number(employerMatchCapPct) || 0)) / 100;
    const maxAnnualMatch = r2(sal * matchCap * matchRate);
    const maxPerPaycheckMatch = r2(payPerPeriod * matchCap * matchRate);

    // Simulate payroll by payroll to detect early max-out & match forfeiture when hasTrueUp === false
    let cumEmployee = 0;
    let cumMatch = 0;
    let maxOutPaycheck = null;
    const schedule = [];

    for (let p = 1; p <= periods; p++) {
      const desired = r2(payPerPeriod * (activePct / 100));
      const remaining = Math.max(0, r2(limits.totalEmployeeLimit - cumEmployee));
      const contrib = Math.min(desired, remaining);
      const prevCum = cumEmployee;
      cumEmployee = r2(cumEmployee + contrib);

      if (maxOutPaycheck === null && cumEmployee >= limits.totalEmployeeLimit - 0.01) {
        maxOutPaycheck = p;
      }

      // Split base vs catch-up for payroll tracking
      const baseRemainingBefore = Math.max(0, r2(limits.baseLimit - prevCum));
      const basePart = r2(Math.min(contrib, baseRemainingBefore));
      const catchUpPart = r2(Math.max(0, contrib - basePart));

      // Per-paycheck employer match (only matches up to matchCap of period pay on actual employee deferral)
      const eligibleContribPct = payPerPeriod > 0 ? Math.min(contrib / payPerPeriod, matchCap) : 0;
      const periodMatch = r2(payPerPeriod * eligibleContribPct * matchRate);
      cumMatch = r2(cumMatch + periodMatch);

      schedule.push({
        paycheck: p,
        grossPay: r2(payPerPeriod),
        employeeTotal: contrib,
        baseDeferral: basePart,
        catchUpDeferral: catchUpPart,
        catchUpType: catchUpPart > 0 ? (mandatoryRothCatchUp ? "Mandatory Roth" : "Pre-Tax or Roth") : "-",
        employerMatch: periodMatch,
        cumulativeEmployee: cumEmployee,
      });
    }

    const rawLost = r2(Math.max(0, maxAnnualMatch - cumMatch));
    // Eliminate sub-dollar cent-rounding dust when every paycheck met the match cap
    const lostMatchWithoutTrueUp = hasTrueUp || rawLost < 0.50 ? 0 : rawLost;
    const earlyMaxOutRisk = !hasTrueUp && maxOutPaycheck !== null && maxOutPaycheck < periods && lostMatchWithoutTrueUp >= 1;

    return {
      age: Math.floor(Number(age) || 0),
      salary: r2(sal),
      payFreq: periods,
      payPerPeriod: r2(payPerPeriod),
      limits,
      mandatoryRothCatchUp,
      rothThreshold2027: IRS_2027.rothCatchUpFicaThreshold,
      idealPerPaycheck,
      idealPct,
      activePct: r2(activePct),
      totalContributed: cumEmployee,
      maxAnnualMatch,
      actualAnnualMatch: hasTrueUp ? maxAnnualMatch : cumMatch,
      lostMatchWithoutTrueUp,
      maxOutPaycheck,
      earlyMaxOutRisk,
      schedule,
    };
  }

  /**
   * 2027 Mandatory $155k Roth Catch-Up Tax & Compounding Impact Simulator
   */
  function calcRothCatchUpImpact({
    filingStatus = "single",
    grossIncome = 210000,
    age = 55,
    priorFicaWages = 175000,
    payFreq = 26,
    yearsToRetire = 12,
    annualReturnPct = 7,
    retirementTaxRatePct = 22,
  } = {}) {
    const limits = getAgeCatchUpLimit2027(age);
    const catchUp = limits.catchUpLimit;
    const triggered = catchUp > 0 && Number(priorFicaWages) > IRS_2027.rothCatchUpFicaThreshold;

    // Compare tax bill if catchUp were Pre-Tax vs Roth (after-tax)
    const taxIfPreTaxCatchUp = calcFederalTax2027({
      filingStatus,
      grossIncome,
      preTaxDeductions: limits.baseLimit + catchUp,
    });
    const taxIfRothCatchUp = calcFederalTax2027({
      filingStatus,
      grossIncome,
      preTaxDeductions: limits.baseLimit,
    });

    const extra2027TaxBill = r2(taxIfRothCatchUp.totalTax - taxIfPreTaxCatchUp.totalTax);
    const perPaycheckCashDrop = payFreq > 0 ? r2(extra2027TaxBill / payFreq) : 0;

    // Long-term compounding comparison (same single year catch-up contribution)
    const yrs = Math.max(1, Math.min(40, Number(yearsToRetire) || 12));
    const r = Math.max(0, Math.min(15, Number(annualReturnPct) || 7)) / 100;
    const retRate = Math.max(0, Math.min(45, Number(retirementTaxRatePct) || 22)) / 100;
    const growthFactor = Math.pow(1 + r, yrs);

    // Roth: full catchUp grows tax-free, but you paid extra2027TaxBill upfront
    const rothFutureValueTaxFree = r2(catchUp * growthFactor);
    // Pre-Tax + investing the upfront tax savings in a taxable account (assuming 15% LTCG on gains)
    const preTaxAccountAfterTax = r2(catchUp * growthFactor * (1 - retRate));
    const sideFundGross = extra2027TaxBill * growthFactor;
    const sideFundAfterCapGains = r2(extra2027TaxBill + Math.max(0, sideFundGross - extra2027TaxBill) * 0.85);
    const preTaxCombinedFutureValue = r2(preTaxAccountAfterTax + sideFundAfterCapGains);
    const rothNetAdvantage = r2(rothFutureValueTaxFree - preTaxCombinedFutureValue);

    return {
      limits,
      triggered,
      ficaThreshold: IRS_2027.rothCatchUpFicaThreshold,
      priorFicaWages: r2(priorFicaWages),
      catchUpAmount: catchUp,
      marginalRatePercent: taxIfRothCatchUp.marginalRatePercent,
      extra2027TaxBill,
      perPaycheckCashDrop,
      yearsToRetire: yrs,
      rothFutureValueTaxFree,
      preTaxCombinedFutureValue,
      rothNetAdvantage,
    };
  }

  /**
   * 2027 Solo 401(k) Self-Employed Maximum Contribution Calculator ($75,000 / $83,500 / $86,750)
   */
  function calcSolo401k2027({
    entityType = "sole_prop",
    netIncome = 180000,
    age = 45,
    otherW2Deferral = 0,
  } = {}) {
    const limits = getAgeCatchUpLimit2027(age);
    const inc = Math.max(0, Number(netIncome) || 0);
    const otherDef = Math.max(0, Number(otherW2Deferral) || 0);
    const remainingEmployeeCap = Math.max(0, limits.baseLimit - otherDef);

    let seTax = 0;
    let halfSeTax = 0;
    let adjustedNet = inc;
    let employeeMax = 0;
    let employerMax = 0;

    if (entityType === "scorp") {
      // S-Corp uses W-2 compensation directly: up to 100% of W-2 for employee deferral, 25% of W-2 for employer profit sharing
      employeeMax = r2(Math.min(remainingEmployeeCap, inc));
      employerMax = r2(inc * 0.25);
    } else {
      // Schedule C Sole Prop / Single-Member LLC:
      // SE taxable earnings = 92.35% of net Schedule C profit; OASDI 12.4% up to SS wage base + Medicare 2.9% uncapped
      const seEarnings = inc * 0.9235;
      const oasdi = Math.min(seEarnings, IRS_2027.ssWageBaseEstimate2027) * 0.124;
      const medicare = seEarnings * 0.029;
      seTax = r2(oasdi + medicare);
      halfSeTax = r2(seTax / 2);
      adjustedNet = Math.max(0, r2(inc - halfSeTax));
      employeeMax = r2(Math.min(remainingEmployeeCap, adjustedNet));
      // Effective 20% of (net profit - 1/2 SE tax) = 25% of net compensation after employer contribution
      employerMax = r2(adjustedNet * 0.20);
    }

    // Combined base employee + employer cannot exceed $75,000 (415(c) cap) OR adjustedNet
    const baseCombinedCap = Math.min(IRS_2027.totalDefinedContribBase, adjustedNet);
    if (employeeMax + employerMax > baseCombinedCap) {
      employerMax = r2(Math.max(0, baseCombinedCap - employeeMax));
    }

    // Catch-up ($8,500 or $11,750) sits ON TOP of the $75,000 415(c) limit, bounded by remaining compensation
    const compLeftForCatchUp = Math.max(0, r2(adjustedNet - employeeMax - employerMax));
    const catchUpAllowed = r2(Math.min(limits.catchUpLimit, compLeftForCatchUp));
    const totalMaxContribution = r2(employeeMax + employerMax + catchUpAllowed);

    return {
      entityType,
      netIncome: r2(inc),
      seTax,
      halfSeTax,
      adjustedNet,
      limits,
      employeeMax,
      employerMax,
      catchUpAllowed,
      totalMaxContribution,
      statutoryCeiling: limits.totalPlanLimit,
    };
  }

  /**
   * 2027 Roth IRA Phase-Out ($158k-$173k / $250k-$260k) & Form 8606 Backdoor Pro-Rata Tax Trap Calculator
   */
  function calcRothIra2027({ filingStatus = "single", magi = 165000, age = 40, existingPreTaxIraBalance = 0, marginalTaxRatePct = 24 } = {}) {
    const st = IRS_2027.rothIraPhaseOut[filingStatus] ? filingStatus : "single";
    const maxContribution = IRS_2027.iraBase + (Number(age) >= 50 ? IRS_2027.iraCatchUp50 : 0);
    const range = IRS_2027.rothIraPhaseOut[st];
    const m = Math.max(0, Number(magi) || 0);
    let directAllowed = maxContribution;
    let status = "full_direct";
    if (m >= range.end) {
      directAllowed = 0;
      status = "backdoor_needed";
    } else if (m > range.start) {
      const ratio = (range.end - m) / (range.end - range.start);
      // IRS rounds reduced Roth IRA limits up to nearest $10 (minimum $200 if > 0)
      directAllowed = Math.max(200, Math.ceil((maxContribution * ratio) / 10) * 10);
      directAllowed = Math.min(maxContribution, directAllowed);
      status = "partial_phaseout";
    }

    // Backdoor Roth Form 8606 Pro-Rata Rule if user converts full maxContribution
    const existingPreTax = Math.max(0, Number(existingPreTaxIraBalance) || 0);
    const totalIraPool = existingPreTax + maxContribution;
    const taxableConversionPct = totalIraPool > 0 ? r2((existingPreTax / totalIraPool) * 100) : 0;
    const taxableConversionDollars = r2(maxContribution * (taxableConversionPct / 100));
    const estimatedProRataTax = r2(taxableConversionDollars * ((Number(marginalTaxRatePct) || 24) / 100));

    return {
      filingStatus: st,
      magi: r2(m),
      phaseOutStart: range.start,
      phaseOutEnd: range.end,
      maxContribution,
      directAllowed,
      status,
      existingPreTaxIraBalance: r2(existingPreTax),
      taxableConversionPct,
      taxableConversionDollars,
      estimatedProRataTax,
      proRataClean: existingPreTax === 0,
    };
  }

  /**
   * 2027 HSA Triple-Tax-Advantage Calculator (IRS Rev. Proc. 2026-24: $4,500 / $9,000 + $1,000 age 55+)
   */
  function calcHsa2027({ coverage = "family", age = 45, employerContribution = 1000, marginalFedPct = 24, stateTaxPct = 5, viaPayrollFica = true, yearsInvested = 20, annualReturnPct = 7 } = {}) {
    const baseCap = coverage === "individual" ? IRS_2027.hsaIndividual : IRS_2027.hsaFamily;
    const catchUp = Number(age) >= 55 ? IRS_2027.hsaCatchUp55 : 0;
    const totalCap = baseCap + catchUp;
    const empContrib = Math.max(0, Math.min(totalCap, Number(employerContribution) || 0));
    const yourMaxContribution = r2(totalCap - empContrib);
    const ficaRate = viaPayrollFica ? 0.0765 : 0;
    const fedRate = Math.max(0, Number(marginalFedPct) || 0) / 100;
    const stRate = Math.max(0, Number(stateTaxPct) || 0) / 100;
    const immediateTaxSaved = r2(yourMaxContribution * (fedRate + stRate + ficaRate));
    const ficaBonusSaved = r2(yourMaxContribution * ficaRate);
    const futureValueTaxFree = r2(totalCap * Math.pow(1 + (Number(annualReturnPct) || 7) / 100, Math.max(1, Number(yearsInvested) || 20)));
    return { coverage, baseCap, catchUp, totalCap, employerContribution: empContrib, yourMaxContribution, immediateTaxSaved, ficaBonusSaved, futureValueTaxFree };
  }

  /**
   * 2027 Combined 403(b)/401(k) + Governmental 457(b) Double-Dip Calculator ($51k / $68k / $74.5k!)
   */
  function calc403b457b2027({ age = 52, salary = 240000, marginalTaxPct = 32 } = {}) {
    const lim = getAgeCatchUpLimit2027(age);
    const plan403bMax = lim.totalEmployeeLimit;
    const plan457bMax = lim.totalEmployeeLimit;
    const combinedMax = plan403bMax + plan457bMax;
    const sal = Math.max(1, Number(salary) || 1);
    const effectiveCombined = Math.min(combinedMax, sal);
    const pctOfSalary = r2((effectiveCombined / sal) * 100);
    const estimatedTaxSaved = r2(effectiveCombined * ((Number(marginalTaxPct) || 32) / 100));
    return { age: Math.floor(Number(age) || 0), tierLabel: lim.label, plan403bMax, plan457bMax, combinedMax, effectiveCombined, pctOfSalary, estimatedTaxSaved };
  }

  const api = {
    IRS_2027,
    getAgeCatchUpLimit2027,
    calcFederalTax2027,
    calc401kPlan,
    calcRothCatchUpImpact,
    calcSolo401k2027,
    calcRothIra2027,
    calcHsa2027,
    calc403b457b2027,
  };

  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
  } else {
    global.Max401k2027 = api;
  }
})(typeof window !== "undefined" ? window : globalThis);
