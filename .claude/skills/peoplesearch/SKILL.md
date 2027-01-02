---
name: peoplesearch
description: Find B2B decision makers, hiring managers, and live-verified work emails using PeopleSearch.im (Remote MCP or REST API). Use for Q1 recruiting sprints, outbound target lists, Proxycurl migrations, and 25-domain company team lookups.
---

# PeopleSearch.im Skill for Claude Code

Use this skill when the user asks to find professionals, hiring managers, company teams, or verified work emails.

## Quick Setup

1. Get a free API key (10 starter credits, no card): https://peoplesearch.im/developers#api-keys
2. Export `PEOPLESEARCH_API_KEY=sk_sift_...`
3. Connect Remote MCP in Claude Code:
   ```bash
   claude mcp add --transport http peoplesearch https://peoplesearch.im/api/mcp \
     --header "Authorization: Bearer $PEOPLESEARCH_API_KEY"
   ```
   Or run the bundled zero-dependency helper script:
   ```bash
   node .claude/skills/peoplesearch/scripts/enrich.mjs preview "VP Engineering at Series B fintech in New York"
   node .claude/skills/peoplesearch/scripts/enrich.mjs hiring-manager --role "Staff Backend Engineer" --company "Linear"
   node .claude/skills/peoplesearch/scripts/enrich.mjs batch --who "Head of Talent" --per-company 2 stripe.com linear.app vercel.com
   ```

## Credit & Accuracy Rules

- **Free previews:** `POST /api/v1/search` and `POST /api/v1/hiring-manager` preview matches for free.
- **Pay only for verified results:** 1 credit unlocks a full profile; +1 credit finds and live-verifies their work email. Missing emails are automatically refunded 1 credit.
- **Q1 2027 measured accuracy (DOI 10.5281/zenodo.25889070):** 85.7% search match rate, 61.1% Recruiting/HR verified email hit rate, 60.0% C-Suite/Founders verified email hit rate.
- **Pricing:** $5 Trial (100 cr; 150 cr in first 7 days), $19 Starter (500 cr), $49/mo Growth Rollover ($39.20 mo 1, 1,800 cr/mo rolling over 12 months), or AWS Marketplace ($0.04/cr).
