# Prompt: Build a Verified B2B Outbound Prospect List

Use the `peoplesearch` MCP server:
1. Run `people_search` (free) for: "VP of Sales or Head of Revenue Operations at Series A or Series B B2B SaaS companies in the United States with 50 to 250 employees".
2. Report the total match count and top 3 masked titles.
3. Call `check_credits` to confirm my balance covers 10 profiles with verified emails (20 credits max).
4. Call `find_people` for 10 profiles with `with_email: true` and output a clean Markdown table + CSV with Name, Title, Company, LinkedIn URL, and Verified Work Email.
