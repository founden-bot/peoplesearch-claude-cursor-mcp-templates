"""
Perplexity Sonar + PeopleSearch.im: Research-to-Verified-Email Q1 Pipeline.

Step 1: Ask Perplexity Sonar (sonar-pro) to discover live target companies matching your ICP
        (e.g., recently funded startups or teams actively hiring in Q1 2027).
Step 2: Batch up to 25 discovered domains in ONE PeopleSearch.im POST /api/v1/companies/people call
        to pull decision makers and live-verified work emails (0 credits on empty domains,
        100% automatic 1-credit refund on email misses).
Step 3: Export verified contacts to CSV.

Requirements:
  pip install peoplesearch>=0.5.1 requests
Env vars:
  PERPLEXITY_API_KEY=pplx-...
  PEOPLESEARCH_API_KEY=sk_sift_...
"""

import csv
import os
import re
import sys
import requests

DOMAIN_RE = re.compile(r"\b(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+(?:com|io|ai|co|dev|app|tech|so|org|net)\b", re.I)
IGNORE = {"perplexity.ai", "peoplesearch.im", "linkedin.com", "github.com", "crunchbase.com", "techcrunch.com"}


def discover_domains_with_perplexity(icp_prompt: str, max_domains: int = 10) -> list[str]:
    key = os.environ.get("PERPLEXITY_API_KEY", "").strip()
    if not key:
        raise RuntimeError("Set PERPLEXITY_API_KEY to run live Perplexity Sonar discovery.")
    resp = requests.post(
        "https://api.perplexity.ai/chat/completions",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        json={
            "model": "sonar-pro",
            "messages": [
                {"role": "system", "content": "Return only company website domains, one per line, with no extra commentary."},
                {"role": "user", "content": icp_prompt},
            ],
            "temperature": 0.1,
        },
        timeout=45,
    )
    resp.raise_for_status()
    content = resp.json()["choices"][0]["message"]["content"]
    seen: list[str] = []
    for match in DOMAIN_RE.findall(content):
        dom = match.lower().lstrip("www.")
        if dom not in IGNORE and dom not in seen:
            seen.append(dom)
        if len(seen) >= max_domains:
            break
    return seen


def enrich_domains_with_peoplesearch(domains: list[str], role: str, per_company: int = 2) -> list[dict]:
    key = os.environ.get("PEOPLESEARCH_API_KEY", "").strip()
    if not key:
        raise RuntimeError("Set PEOPLESEARCH_API_KEY (free 10 credits at https://peoplesearch.im/developers).")
    resp = requests.post(
        "https://peoplesearch.im/api/v1/companies/people",
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": "peoplesearch-perplexity-pipeline/1.0.0",
        },
        json={"companies": domains[:25], "who": role, "perCompany": per_company, "withEmail": True},
        timeout=90,
    )
    resp.raise_for_status()
    rows: list[dict] = []
    for entry in resp.json().get("results", []):
        company = entry.get("company", "")
        for item in entry.get("people", []):
            p = item.get("profile") or {}
            rows.append({
                "company_domain": company,
                "name": p.get("name", ""),
                "title": p.get("title", ""),
                "company": p.get("company", ""),
                "email": p.get("email", "") if p.get("emailStatus") == "found" else "",
                "email_status": p.get("emailStatus", ""),
                "linkedin_url": p.get("linkedinUrl", ""),
            })
    return rows


def main() -> None:
    icp = sys.argv[1] if len(sys.argv) > 1 else "List 10 US Series A or B developer-tools startups hiring engineers right now."
    role = sys.argv[2] if len(sys.argv) > 2 else "VP of Engineering or Head of Talent"
    out_csv = sys.argv[3] if len(sys.argv) > 3 else "q1_verified_contacts.csv"

    domains = discover_domains_with_perplexity(icp, max_domains=10)
    print(f"Perplexity Sonar found {len(domains)} domains: {', '.join(domains)}")
    rows = enrich_domains_with_peoplesearch(domains, role=role, per_company=2)

    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["company_domain", "name", "title", "company", "email", "email_status", "linkedin_url"])
        writer.writeheader()
        writer.writerows(rows)
    verified = sum(1 for r in rows if r["email"])
    print(f"Wrote {len(rows)} profiles ({verified} live-verified work emails) to {out_csv}")


if __name__ == "__main__":
    main()
