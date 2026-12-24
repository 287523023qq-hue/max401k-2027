/**
 * Max401k 2027 Hybrid Cloudflare Worker:
 * - POST/GET/OPTIONS /mcp -> Official IRS Notice 2026-66 & Rev. Proc. 2026-24 Remote MCP Server
 * - All other routes      -> Static Assets (env.ASSETS)
 */
import calcMod from "../public/calc2027.js";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, POST, DELETE, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type, Accept, Mcp-Session-Id, Mcp-Protocol-Version, Authorization",
  "Access-Control-Expose-Headers": "Mcp-Session-Id",
};

const TOOLS = [
  {
    name: "calc_2027_401k_paycheck",
    description: "Calculate exact 2027 US 401(k) deferral limits ($25,500 base, $34,000 age 50+, $37,250 ages 60-63 under IRS Notice 2026-66), optimal per-paycheck %, Employer Match True-Up Trap loss, and the $155,000 Mandatory Roth Catch-Up rule.",
    inputSchema: {
      type: "object",
      properties: {
        age: { type: "integer", default: 55 },
        salary: { type: "number", default: 185000 },
        prior_fica_wages: { type: "number", default: 175000, description: "2026 W-2 Box 3 FICA wages for the $155,000 Mandatory Roth Catch-Up check." },
        pay_freq: { type: "integer", enum: [12, 24, 26, 52], default: 26 },
        employer_match_cap_pct: { type: "number", default: 4 },
        employer_match_rate_pct: { type: "number", default: 100 },
        has_true_up: { type: "boolean", default: false },
        chosen_pct: { type: "number", description: "Optional custom deferral % to test front-loading match forfeiture." },
      },
    },
  },
  {
    name: "calc_2027_roth_catchup_impact",
    description: "Calculate exact 2027 federal tax increase and long-term compounding delta for the SECURE 2.0 $155,000 Mandatory Roth Catch-Up rule ($8,500 or $11,750 catch-up).",
    inputSchema: {
      type: "object",
      properties: {
        filing_status: { type: "string", enum: ["single", "mfj", "hoh"], default: "single" },
        gross_income: { type: "number", default: 220000 },
        age: { type: "integer", default: 61 },
        prior_fica_wages: { type: "number", default: 175000 },
        years_to_retire: { type: "integer", default: 12 },
        retirement_tax_rate_pct: { type: "number", default: 24 },
      },
    },
  },
  {
    name: "calc_2027_solo_401k",
    description: "Calculate exact 2027 Solo 401(k) maximum contribution ($75,000 base / $83,500 age 50+ / $86,750 ages 60-63) for Schedule C Sole Proprietors or S-Corp W-2 owners.",
    inputSchema: {
      type: "object",
      properties: {
        entity_type: { type: "string", enum: ["sole_prop", "scorp"], default: "sole_prop" },
        net_income: { type: "number", default: 180000 },
        age: { type: "integer", default: 48 },
        other_w2_deferral: { type: "number", default: 0 },
      },
    },
  },
  {
    name: "calc_2027_roth_ira_and_hsa",
    description: "Calculate 2027 Roth IRA MAGI phase-out ($158k-$173k Single / $250k-$260k MFJ, $7,500/$8,600 cap), Backdoor Form 8606 Pro-Rata tax trap, and 2027 HSA limits ($4,500/$9,000 + $1,000 age 55+).",
    inputSchema: {
      type: "object",
      properties: {
        filing_status: { type: "string", enum: ["single", "mfj", "hoh", "mfs"], default: "single" },
        magi: { type: "number", default: 185000 },
        age: { type: "integer", default: 45 },
        existing_pretax_ira: { type: "number", default: 0 },
        hsa_coverage: { type: "string", enum: ["individual", "family"], default: "family" },
        employer_hsa_contrib: { type: "number", default: 1000 },
      },
    },
  },
];

function jsonRes(body, status = 200, extra = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", ...CORS, ...extra },
  });
}

async function handleMcp(request) {
  const method = request.method.toUpperCase();
  if (method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
  if (method === "DELETE") return new Response(null, { status: 200, headers: CORS });
  if (method === "GET") {
    return jsonRes({
      name: "cc.eu.gaoyaguo/us-retirement-2027",
      version: "1.0.0",
      protocol: "MCP Streamable HTTP (JSON-RPC 2.0)",
      endpoint: request.url,
      web_suite: "https://max401k-2027.max401k-2027.workers.dev/",
      tools: TOOLS.map((t) => ({ name: t.name, description: t.description })),
    });
  }
  if (method !== "POST") return jsonRes({ error: "Method Not Allowed" }, 405);

  let msg;
  try { msg = await request.json(); } catch { return jsonRes({ jsonrpc: "2.0", id: null, error: { code: -32700, message: "Invalid JSON" } }, 400); }

  const eng = calcMod?.calc401kPlan ? calcMod : globalThis.Max401k2027;
  const runOne = (p) => {
    if (!p || p.jsonrpc !== "2.0") return { jsonrpc: "2.0", id: p?.id ?? null, error: { code: -32600, message: "Invalid JSON-RPC" } };
    if (p.method?.startsWith("notifications/")) return null;
    if (p.method === "initialize") {
      return {
        jsonrpc: "2.0", id: p.id,
        result: {
          protocolVersion: typeof p.params?.protocolVersion === "string" ? p.params.protocolVersion : "2025-03-26",
          capabilities: { tools: { listChanged: false } },
          serverInfo: { name: "cc.eu.gaoyaguo/us-retirement-2027", version: "1.0.0" },
          instructions: "Deterministic IRS Notice 2026-66 & Rev. Proc. 2026-24 calculators for 2027 US 401(k), $155k Mandatory Roth Catch-Up, Solo 401(k), Roth IRA Pro-Rata, and HSA.",
        },
      };
    }
    if (p.method === "ping") return { jsonrpc: "2.0", id: p.id, result: {} };
    if (p.method === "tools/list") return { jsonrpc: "2.0", id: p.id, result: { tools: TOOLS } };
    if (p.method === "tools/call") {
      const name = p.params?.name;
      const a = p.params?.arguments || {};
      try {
        let data;
        if (name === "calc_2027_401k_paycheck") {
          const r = eng.calc401kPlan({
            age: a.age ?? 55, salary: a.salary ?? 185000, priorFicaWages: a.prior_fica_wages ?? 175000,
            payFreq: a.pay_freq ?? 26, employerMatchCapPct: a.employer_match_cap_pct ?? 4,
            employerMatchRatePct: a.employer_match_rate_pct ?? 100, hasTrueUp: Boolean(a.has_true_up),
            chosenPct: a.chosen_pct ?? null,
          });
          const { schedule, ...summary } = r;
          data = { ...summary, first_3_paychecks: schedule.slice(0, 3), interactive_planner_csv: "https://max401k-2027.max401k-2027.workers.dev/" };
        } else if (name === "calc_2027_roth_catchup_impact") {
          data = {
            ...eng.calcRothCatchUpImpact({
              filingStatus: a.filing_status ?? "single", grossIncome: a.gross_income ?? 220000,
              age: a.age ?? 61, priorFicaWages: a.prior_fica_wages ?? 175000,
              yearsToRetire: a.years_to_retire ?? 12, retirementTaxRatePct: a.retirement_tax_rate_pct ?? 24,
            }),
            interactive_calculator: "https://max401k-2027.max401k-2027.workers.dev/roth-catch-up-155k/",
          };
        } else if (name === "calc_2027_solo_401k") {
          data = {
            ...eng.calcSolo401k2027({
              entityType: a.entity_type ?? "sole_prop", netIncome: a.net_income ?? 180000,
              age: a.age ?? 48, otherW2Deferral: a.other_w2_deferral ?? 0,
            }),
            interactive_calculator: "https://max401k-2027.max401k-2027.workers.dev/solo-401k-2027/",
          };
        } else if (name === "calc_2027_roth_ira_and_hsa") {
          data = {
            roth_ira_2027: eng.calcRothIra2027({
              filingStatus: a.filing_status ?? "single", magi: a.magi ?? 185000,
              age: a.age ?? 45, existingPreTaxIraBalance: a.existing_pretax_ira ?? 0,
            }),
            hsa_2027: eng.calcHsa2027({
              coverage: a.hsa_coverage ?? "family", age: a.age ?? 45,
              employerContribution: a.employer_hsa_contrib ?? 1000,
            }),
            interactive_calculators: {
              roth_ira: "https://max401k-2027.max401k-2027.workers.dev/roth-ira-backdoor-2027/",
              hsa: "https://max401k-2027.max401k-2027.workers.dev/hsa-2027/",
            },
          };
        } else {
          throw new Error(`Unknown tool: ${name}`);
        }
        return { jsonrpc: "2.0", id: p.id, result: { content: [{ type: "text", text: JSON.stringify(data, null, 2) }], structuredContent: data, isError: false } };
      } catch (err) {
        return { jsonrpc: "2.0", id: p.id, result: { content: [{ type: "text", text: String(err?.message || err) }], isError: true } };
      }
    }
    return { jsonrpc: "2.0", id: p.id, error: { code: -32601, message: `Method not found: ${p.method}` } };
  };

  const sid = request.headers.get("Mcp-Session-Id") || crypto.randomUUID();
  const extra = { "Mcp-Session-Id": sid };
  if (Array.isArray(msg)) {
    const out = msg.map(runOne).filter(Boolean);
    return out.length ? jsonRes(out, 200, extra) : new Response(null, { status: 202, headers: { ...CORS, ...extra } });
  }
  const out = runOne(msg);
  return out ? jsonRes(out, 200, extra) : new Response(null, { status: 202, headers: { ...CORS, ...extra } });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/mcp" || url.pathname === "/mcp/") {
      return handleMcp(request);
    }
    return env.ASSETS.fetch(request);
  },
};
