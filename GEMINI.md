# PeopleSearch.im Extension for Gemini CLI

Use the connected `peoplesearch` MCP server (`https://peoplesearch.im/api/mcp`) whenever the user wants to find B2B professionals, hiring managers, company teams, or live-verified work emails.

## Tool Workflow

1. **Preview free first:** Call `search_people` (plain-English query) or `find_hiring_manager` (job URL or role + company) before spending credits.
2. **Batch up to 25 domains in one call:** For account lists (recruiting or outbound sprints), prefer `find_people_at_companies` (`POST /api/v1/companies/people`, up to 25 domains per request; 0 credits charged for empty domains).
3. **Zero wasted credits on email misses:** 1 credit opens a full profile, +1 credit verifies a work email. Every unfound work email triggers an automatic 1-credit refund.
4. **Key & credits:** Set `PEOPLESEARCH_API_KEY` from https://peoplesearch.im/developers#api-keys (10 free starter credits, no card required). Self-serve packs start at $5 (valid 12 months); Growth Monthly is $49/mo ($39.20 Month 1, 1,800 cr/mo with 12-month rollover); AWS Marketplace is $0.04/cr pay-as-you-go.
