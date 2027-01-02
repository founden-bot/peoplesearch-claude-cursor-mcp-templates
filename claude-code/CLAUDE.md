# PeopleSearch.im Rules for Claude Code & Claude Desktop (2027)

Remote MCP server: `https://peoplesearch.im/api/mcp` (Streamable HTTP + OAuth 2.1 or `Authorization: Bearer $PEOPLESEARCH_API_KEY`).

## Tool Selection
- Use `people_search` / `company_search` first (0 credits) to verify company domains, headcount, and role match before unlocking.
- Use `find_new_decision_makers` prompt or `max_role_months: 6` + `role_recency_mode: "new_hire"` for newly hired Q1 leaders.
- Use batch tools (`find_work_emails` up to 25/call, `find_linkedin_profiles` up to 25/call, `verify_emails` up to 50/call) instead of per-person loops.
- Empty email lookups refund automatically; searching previews is free.
- One-time packs ($5 to $499, valid 12 months, optional Auto-Top-Up, $0 seat fees) and Monthly Rollover plans (20% off Month 1 through Jan 15, 2027): https://peoplesearch.im/pricing
