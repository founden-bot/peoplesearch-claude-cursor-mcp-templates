# PeopleSearch.im MCP Configs and Prompt Packs (Claude, Perplexity, Gemini CLI, Codex, VS Code, Cursor, Windsurf, Cline)

Drop-in Model Context Protocol (MCP) configuration files, agent rules, and B2B prospecting prompt workflows for connecting **Claude Code**, **Claude Desktop**, **Cursor**, **Windsurf**, **Cline**, and **Gemini CLI** to PeopleSearch.im.

## Quick Install by Assistant

- **Claude (Web, Desktop, Code):** Install the official [PeopleSearch.im Claude Plugin](https://peoplesearch.im/mcp/claude?utm_source=github&utm_medium=readme&utm_campaign=templates) or add remote MCP `https://peoplesearch.im/api/mcp` with OAuth 2.1.
- **Perplexity (Custom MCP Connector):** Copy `perplexity/connector.json` (`https://peoplesearch.im/api/mcp`, Streamable HTTP + OAuth 2.1). Full guides: [peoplesearch.im/mcp/perplexity](https://peoplesearch.im/mcp/perplexity?utm_source=github&utm_medium=readme&utm_campaign=templates) and [Perplexity MCP cookbook](https://peoplesearch.im/developers/cookbooks/perplexity-mcp).
- **Gemini CLI Extension:** `gemini extensions install https://github.com/founden-bot/peoplesearch-mcp` (listed in the official Gemini CLI Extensions Gallery). Guide: [peoplesearch.im/developers/cookbooks/gemini-cli-mcp](https://peoplesearch.im/developers/cookbooks/gemini-cli-mcp).
- **Codex CLI & VS Code:** Copy `codex/config.toml` or `vscode/mcp.json`. Guide: [peoplesearch.im/developers/cookbooks/codex-vscode-mcp](https://peoplesearch.im/developers/cookbooks/codex-vscode-mcp).
- **Agent Skills (`skills.sh`):** `npx -y skills add founden-bot/peoplesearch-mcp` (works across Claude Code, Cursor, Gemini CLI, Codex, and Windsurf).
- **Context7 Live Docs:** Use `/founden-bot/peoplesearch-mcp` or `/founden-bot/peoplesearch-claude-cursor-mcp-templates` in Context7.
- **Q1 2027 Multi-Assistant Prospecting Guide:** [Claude, Perplexity & Gemini CLI verified work emails without seat fees](https://peoplesearch.im/blog/q1-2027-b2b-prospecting-claude-perplexity-gemini-mcp) (Monthly Rollover Plans from $19/mo with 20% off Month 1 auto-applied, or one-time packs from $5, valid for 12 months).
- **Pricing:** Free masked search preview with no account, 10 free credits on signup, and one-time pay-as-you-go packs starting at **$5 for 100 credits** ($0.05/credit, valid for 12 months, no subscription). Unfound emails are refunded automatically.

## Hosted Remote MCP vs Local Stdio

- **Hosted Streamable-HTTP MCP (recommended, zero install):** `https://peoplesearch.im/api/mcp` (supports OAuth 2.1 PKCE + DCR or `Authorization: Bearer sk_sift_...`).
- **Local Stdio MCP (via npm `peoplesearch-mcp`):** `npx -y peoplesearch-mcp` with `PEOPLESEARCH_API_KEY`.

## Included Configs

- `claude-code/.mcp.json`: Project-level Claude Code MCP server configuration.
- `claude-desktop/claude_desktop_config.json`: Claude Desktop `mcpServers` config.
- `cursor/.cursor/mcp.json` & `cursor/.cursorrules`: Cursor IDE MCP config plus prospecting guardrails (always run free `people_search` preview before unlocking).
- `windsurf/mcp_config.json`: Windsurf Cascade MCP configuration.
- `cline/cline_mcp_settings.json`: Cline VS Code extension MCP configuration.
- `gemini-cli/settings.json`: Gemini CLI MCP configuration.
- `prompts/`: Reusable B2B outbound, executive recruiting, and ABM buying-committee prompts.

## Live MCP Tools Exposed (26 Tools, Plus 6 Built-in Prompts)

`people_search`, `reveal_profile`, `find_people`, `fetch_email`, `find_work_email`, `find_work_emails`, `verify_email`, `verify_emails`, `find_company_emails`, `reverse_email_lookup`, `find_linkedin_profile`, `find_linkedin_profiles`, `lookup_linkedin_profile`, `find_email_from_linkedin`, `lookup_company`, `company_search`, `check_credits`.

## API Keys and Prepaid Stripe Credit Packs

1. Get an API key (`sk_sift_...`) at [peoplesearch.im/developers](https://peoplesearch.im/developers) (10 free credits included; preview search works keyless).
2. Top up with one-time prepaid Stripe credit packs at [peoplesearch.im/pricing](https://peoplesearch.im/pricing) (credits are valid for 12 months from purchase, zero seat fees, no required subscription):

| Pack | Price (One-Time) | Credits | Cost / Credit | Typical Output |
| :--- | :--- | :--- | :--- | :--- |
| Trial | $5 | 100 | $0.050 | ~50 full profiles with verified work emails |
| Starter | $19 | 500 | $0.038 | ~250 full profiles with verified work emails |
| Scale | $50 | 1,800 | $0.028 | ~900 full profiles with verified work emails |
| Agency | $150 | 5,600 | $0.027 | ~2,800 full profiles with verified work emails |
| Enterprise Bulk | $299 | 11,000 | $0.027 | ~5,500 full profiles with verified work emails |
| Volume Team | $499 | 19,000 | $0.026 | ~9,500 full profiles with verified work emails |

Optional monthly rollover plans ($19/mo for 600 credits, $49/mo for 1,800 credits, $149/mo for 6,000 credits) and pay-per-call HTTP 402 endpoints (x402 USDC on Base and Stripe MPP on Tempo USDC.e) are also available. Credits spent on work email lookups are refunded automatically if no verified address is found.



## Ready-to-Run Agent & CI Templates (`templates/`)

- `templates/crewai-peoplesearch-agent.py`: CrewAI B2B outbound researcher combining plain-English people search and 24/7 live company domain intel.
- `templates/openai-agents-peoplesearch.py`: OpenAI Agents SDK connected directly to `https://peoplesearch.im/api/mcp` over Streamable HTTP.
- `templates/x402-mpp-agent-quickstart.mjs`: Zero-signup HTTP 402 pay-per-call quickstart for x402 (Base USDC) & Stripe MPP (Tempo USDC.e). Full guide: https://peoplesearch.im/developers/x402
- `templates/github-action-lead-enrichment.yml`: Scheduled weekly B2B lead enrichment workflow using `founden-bot/peoplesearch-action@v1`. Full guide: https://peoplesearch.im/developers/cli

## High-Volume Packs ($5 to $499), Auto-Top-Up & Teams

- **One-time prepaid packs (valid for 12 months, $0 seat fees):** Trial **$5** (100 cr; 150 cr with week-1 +50% Welcome bonus), Starter **$19** (500 cr), Scale **$50** (1,800 cr), Agency **$150** (5,600 cr), Enterprise Bulk **$299** (11,000 cr), and Volume Team **$499** (19,000 cr, $0.026/cr).
- **Threshold Auto-Top-Up:** Opt in on any $19 to $499 pack so your balance refills automatically at 50 credits (configurable threshold 5 to 10,000 cr and monthly cap up to $20,000/mo, off anytime).
- **Verified-only CSV deliverability & zero duplicate spend:** Separate mail-server-confirmed (`Verified`) addresses from uncertain rows, refund unfound emails automatically, skip previously unlocked people (`newOnly` / `new_only`), and download instant Stripe PDF team invoices.
- **Built for recruiters, outbound sales teams, researchers, and AI-agent developers:** Estimate shared team credit pools at <https://peoplesearch.im/teams?utm_source=github&utm_medium=readme>, or read the [2027 pay-as-you-go contact lookup guide](https://peoplesearch.im/blog/pay-as-you-go-b2b-contact-lookup-without-annual-contracts-2027?utm_source=github&utm_medium=readme).

## 2027 Assistant Playbooks & Open Benchmark
- **Claude Code & Claude Desktop rules:** [`claude-code/CLAUDE.md`](./claude-code/CLAUDE.md)
- **Perplexity Custom MCP recruiting & RevOps playbooks:** [`perplexity/sales-ops-recruiting-playbooks.md`](./perplexity/sales-ops-recruiting-playbooks.md)
- **Gemini CLI instructions & extension setup:** [`gemini-cli/GEMINI.md`](./gemini-cli/GEMINI.md)
- **Runnable multi-assistant workflows:** [founden-bot/peoplesearch-workflows/perplexity-claude-gemini-mcp](https://github.com/founden-bot/peoplesearch-workflows/tree/main/perplexity-claude-gemini-mcp)
- **Q1 2027 MCP & Pay-As-You-Go Pricing Benchmark (JSON + CSV):** [Zenodo DOI 10.5281/zenodo.25887307](https://zenodo.org/records/25887307)

## Run Worked Q1 2027 Examples in One Click (Google Colab, Free Keyless Previews)

Launch directly in your browser (Part 1 runs with zero account and zero API key):

- **Q1 Recruiting & Hiring Manager Sprint:** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/peoplesearch-python/blob/main/examples/notebooks/q1_recruiting_hiring_manager_sprint.ipynb) (`find_hiring_manager`, `deliver_people(..., new_only=True)`, CSV export)
- **25-Domain B2B Company-List Enrichment:** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/peoplesearch-python/blob/main/examples/notebooks/q1_b2b_company_list_enrichment.ipynb) (`POST /api/v1/companies/people`, 0 credits on empty companies, CSV export)
- **Claude, Gemini & Perplexity MCP Agent:** [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/peoplesearch-python/blob/main/examples/notebooks/q1_claude_gemini_perplexity_mcp_agent.ipynb) (Anthropic Claude tool schemas, Google ADK, Perplexity & Remote MCP `https://peoplesearch.im/api/mcp`)

**Q1 2027 Billing & Procurement:** Start with 10 free credits, a **$5 Trial pack (150 credits w/ +50% welcome bonus)**, **Growth Monthly Rollover ($39.20 Month 1 through Jan 15, then $49/mo for 1,800 rollover credits, cancel in 1 click)** at [peoplesearch.im/pricing?billing=monthly](https://peoplesearch.im/pricing?billing=monthly), or metered hourly enterprise billing (**$0.04/credit**, AWS Standard Contract) on [AWS Marketplace](https://peoplesearch.im/developers/aws-marketplace). Audited Q1 2027 accuracy dataset: [DOI 10.5281/zenodo.25889070](https://zenodo.org/records/25889070).

## Claude Code Skill, Gemini CLI Extension & Perplexity Sonar Pipelines

Native non-ChatGPT installs included in this repo and in [`founden-bot/peoplesearch-claude-gemini-perplexity-kit`](https://github.com/founden-bot/peoplesearch-claude-gemini-perplexity-kit):

- **Claude Code Skill:** `.claude/skills/peoplesearch/SKILL.md` + zero-dependency `scripts/enrich.mjs` CLI
- **Gemini CLI 1-command extension:** `gemini extensions install https://github.com/founden-bot/peoplesearch-claude-cursor-mcp-templates` (uses `gemini-extension.json` + `GEMINI.md`)
- **Perplexity Sonar -> Verified Work Emails:** `examples/perplexity_sonar_to_verified_emails.py` and `.mjs` (25-domain batch via `POST /api/v1/companies/people`)
- **Vercel AI SDK (Claude / Gemini / Perplexity):** `npm install peoplesearch-ai-sdk@2.2.0`
- **Mastra AI Agents:** `npm install mastra-peoplesearch@1.0.0`
- **Windmill Bun/TS Workflows:** `npm install windmill-peoplesearch@1.0.0`
- **Proxycurl Drop-in Replacement:** `npm install peoplesearch-proxycurl-shim@1.2.0`
- **Q1 2027 Live Accuracy Benchmark (DOI):** https://doi.org/10.5281/zenodo.25889070

## Go SDK, Homebrew CLI & Zero-Approval Spreadsheet Kits
- **Go SDK & CLI (`pkg.go.dev`)**: `go get github.com/founden-bot/peoplesearch-go@v1.0.0` · `brew install founden-bot/tap/peoplesearch` ([founden-bot/peoplesearch-go](https://github.com/founden-bot/peoplesearch-go))
- **Google Sheets (Copy-Paste Apps Script)** & **Microsoft Excel (Power Query M / Office Scripts)**: 7 live formulas + 1-click 25-company bulk enrichment ([founden-bot/peoplesearch-workflows](https://github.com/founden-bot/peoplesearch-workflows/tree/main/google-sheets-apps-script))
- **Agent Skills (`skills.sh`)**: `npx -y skills add founden-bot/peoplesearch-claude-gemini-perplexity-kit` (`peoplesearch-recruiting`, `clay-peoplesearch`, `peoplesearch-google-sheets`, `peoplesearch-go`)
