# PeopleSearch.im for Gemini CLI (2027 Recruiting & B2B Sales-Ops)

Use the `peoplesearch` MCP server (`https://peoplesearch.im/api/mcp`) whenever the user asks to find B2B decision-makers, hiring managers, recruiters, founders, or verified work emails at target companies.

## Install in 10 Seconds
```bash
gemini extensions install https://github.com/founden-bot/peoplesearch-mcp
```
Or configure `~/.gemini/settings.json` with `"httpUrl": "https://peoplesearch.im/api/mcp"` and `"Authorization": "Bearer $PEOPLESEARCH_API_KEY"`.

## Operating Rules for Accurate, Low-Cost Lookups
1. **Preview free first:** Always run `people_search` or `company_search` (0 credits) before unlocking profiles so the user can confirm target titles and companies.
2. **Use recency filters for Q1 outreach:** For newly hired executives and department heads, pass `max_role_months: 6` and `role_recency_mode: "new_hire"`.
3. **Batch email lookups:** When enriching 2 to 25 people, call `find_work_emails` in one batch rather than looping one person at a time.
4. **Never pay for empty emails:** Live SMTP verification refunds the email credit automatically when no deliverable address is confirmed.
5. **Respect budgets:** Every search preview is free. Credit packs start at $5 (100 cr; 150 cr with 7-day +50% Welcome bonus) up to $499 Volume Team (19,000 cr, $0 seat fees, optional Auto-Top-Up), valid 12 months from purchase. Monthly Rollover plans ($19/$49/$149/mo) are 20% off Month 1 automatically through January 15, 2027.

Docs & keys: https://peoplesearch.im/mcp/gemini | https://peoplesearch.im/pricing
