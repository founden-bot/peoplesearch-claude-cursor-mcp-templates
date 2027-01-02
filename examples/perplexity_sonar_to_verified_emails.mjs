/**
 * Perplexity Sonar + PeopleSearch.im (Node.js 18+, zero external dependencies).
 * Discovers live target company domains via Perplexity Sonar and enriches decision makers
 * in a single 25-domain batch call to PeopleSearch.im.
 */

const DOMAIN_RE = /\b(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+(?:com|io|ai|co|dev|app|tech|so|org|net)\b/gi;
const IGNORE = new Set(["perplexity.ai", "peoplesearch.im", "linkedin.com", "github.com", "crunchbase.com"]);

export async function runPipeline({
  icpPrompt = "List 8 Series A or B B2B SaaS companies in New York or San Francisco hiring sales leaders.",
  role = "VP of Sales or Head of Growth",
  perCompany = 2,
} = {}) {
  const pplxKey = (process.env.PERPLEXITY_API_KEY || "").trim();
  const psKey = (process.env.PEOPLESEARCH_API_KEY || "").trim();
  if (!pplxKey || !psKey) throw new Error("Set PERPLEXITY_API_KEY and PEOPLESEARCH_API_KEY.");

  const r1 = await fetch("https://api.perplexity.ai/chat/completions", {
    method: "POST",
    headers: { Authorization: `Bearer ${pplxKey}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      model: "sonar-pro",
      messages: [
        { role: "system", content: "Return only company website domains, one per line." },
        { role: "user", content: icpPrompt },
      ],
      temperature: 0.1,
    }),
  });
  if (!r1.ok) throw new Error(`Perplexity HTTP ${r1.status}`);
  const text = (await r1.json()).choices?.[0]?.message?.content || "";
  const domains = [...new Set((text.match(DOMAIN_RE) || []).map((d) => d.toLowerCase().replace(/^www\./, "")))]
    .filter((d) => !IGNORE.has(d))
    .slice(0, 25);

  const r2 = await fetch("https://peoplesearch.im/api/v1/companies/people", {
    method: "POST",
    headers: {
      Authorization: `Bearer ${psKey}`,
      "Content-Type": "application/json",
      "User-Agent": "peoplesearch-perplexity-pipeline-js/1.0.0",
    },
    body: JSON.stringify({ companies: domains, who: role, perCompany, withEmail: true }),
  });
  if (!r2.ok) throw new Error(`PeopleSearch.im HTTP ${r2.status}`);
  return { domains, ...(await r2.json()) };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const result = await runPipeline();
  console.log(JSON.stringify(result, null, 2));
}
