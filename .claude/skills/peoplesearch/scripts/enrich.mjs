#!/usr/bin/env node
/**
 * Zero-dependency CLI helper for the PeopleSearch.im Claude Code Skill.
 *
 * Commands:
 *   preview "<plain-English query>"
 *   hiring-manager --role "<role>" --company "<company>" | --url "<job url>"
 *   batch --who "<role>" [--per-company 2] [--no-email] domain1.com domain2.com ...
 */

export async function runApi(path, body, { apiKey = process.env.PEOPLESEARCH_API_KEY, baseUrl = "https://peoplesearch.im", fetchImpl = globalThis.fetch } = {}) {
  const key = (apiKey || "").trim();
  const headers = {
    "Content-Type": "application/json",
    "User-Agent": "peoplesearch-claude-skill/1.0.0",
    ...(key ? { Authorization: `Bearer ${key}` } : {}),
  };
  const res = await fetchImpl(`${baseUrl.replace(/\/$/, "")}${path}`, {
    method: "POST",
    headers,
    body: JSON.stringify(body),
  });
  const data = await res.json().catch(() => ({}));
  return { status: res.status, ok: res.ok, data };
}

export function parseArgs(argv) {
  const [cmd, ...rest] = argv;
  const flags = {};
  const pos = [];
  for (let i = 0; i < rest.length; i++) {
    const a = rest[i];
    if (a === "--no-email") {
      flags.withEmail = false;
    } else if (a.startsWith("--") && i + 1 < rest.length) {
      flags[a.slice(2)] = rest[++i];
    } else {
      pos.push(a);
    }
  }
  return { cmd, flags, pos };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const { cmd, flags, pos } = parseArgs(process.argv.slice(2));
  if (cmd === "preview") {
    const query = pos.join(" ").trim();
    if (!query) { console.error("Usage: enrich.mjs preview \"<query>\""); process.exit(1); }
    const out = await runApi("/api/v1/search", { entity: "people", query, limit: Number(flags.limit || 10) });
    console.log(JSON.stringify(out, null, 2));
  } else if (cmd === "hiring-manager") {
    const payload = flags.url ? { url: flags.url } : { role: flags.role, company: flags.company };
    if (!payload.url && !(payload.role && payload.company)) {
      console.error("Usage: enrich.mjs hiring-manager --role \"<role>\" --company \"<company>\"");
      process.exit(1);
    }
    const out = await runApi("/api/v1/hiring-manager", payload);
    console.log(JSON.stringify(out, null, 2));
  } else if (cmd === "batch") {
    if (pos.length === 0) { console.error("Usage: enrich.mjs batch --who \"VP Sales\" stripe.com linear.app"); process.exit(1); }
    const out = await runApi("/api/v1/companies/people", {
      companies: pos.slice(0, 25),
      who: flags.who || "Head of Talent or VP Sales",
      perCompany: Number(flags["per-company"] || 2),
      withEmail: flags.withEmail !== false,
    });
    console.log(JSON.stringify(out, null, 2));
  } else {
    console.error("Commands: preview | hiring-manager | batch");
    process.exit(1);
  }
}
