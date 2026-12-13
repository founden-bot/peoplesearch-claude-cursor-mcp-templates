# Prompt: Map Decision Makers Across Target Accounts

Given a list of target company domains, use `peoplesearch`:
1. Call `people_search` scoped to `company_domains` and `job_titles: ["CEO", "Founder", "CTO", "VP Engineering", "VP Sales"]`.
2. Unlock the top 2 decision makers per account with `find_people` (`with_email: true`).
3. Verify any existing contact emails with `verify_emails` and flag undeliverable addresses before CRM import.
