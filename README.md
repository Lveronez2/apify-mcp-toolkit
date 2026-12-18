# Apify MCP & B2B Web Tools Toolkit

Ready-to-use **Model Context Protocol (MCP)** configurations, **importable n8n workflow templates**, and **API/CLI starters** for 7 production Apify Actors built for **AI coding agents (Claude Code, Cursor, Windsurf, Cline)** and **B2B RevOps / Compliance automation**.

Every tool runs on Apify Cloud (`LIMITED_PERMISSIONS`), returns flat schema-validated JSON, and uses transparent Pay-Per-Event pricing (Apify's free tier includes **$5/month in free usage**).

---

## Live Tools Catalog

### AI Coding & Web Engineering Pack (MCP-first)

| Tool | What it does | Pricing | Try on Apify Store |
|---|---|---|---|
| **Design System & Brand Tokens Extractor** | Extracts any site's real computed colors, semantic roles, WCAG contrast, fonts, CSS variables, SVG logos, Tailwind config, W3C tokens, and `DESIGN.md`. | `$0.01 / site` (`$10/1K`) | [Open Actor](https://apify.com/lveronez2/design-system-brand-extractor) |
| **Pre-Launch Website QA & AI-Readiness Auditor** | One-call Playwright + HTTP launch check: JS console errors, 4xx/5xx, mobile overflow, SEO/OG, security headers, `llms.txt` / `GPTBot` / `ClaudeBot` readiness, `0–100` score, and `fix_plan`. | `$0.01 / page` (`$10/1K`) | [Open Actor](https://apify.com/lveronez2/prelaunch-website-qa-auditor) |
| **Docs-to-Context & `llms.txt` Packager** | Converts any API/library docs site into a boilerplate-free, token-budgeted `CONTEXT.md` + per-page RAG JSON. Auto-discovers `llms.txt` & sitemaps and preserves code blocks. | `$0.002 / page` (`$2/1K`) | [Open Actor](https://apify.com/lveronez2/docs-to-context-mcp) |

### B2B Data, Sales Triggers & Compliance Pack (API + n8n + MCP)

| Tool | What it does | Pricing | Try on Apify Store |
|---|---|---|---|
| **Domain → Company Intelligence** | Turns bare domains into tech stack fingerprints, DNS MX mail provider (Google/Microsoft), RDAP registration age, LinkedIn/social links, generic contacts, and AI crawler `robots.txt` policy. | Free 25 domains/run, then `$0.02 / domain` | [Open Actor](https://apify.com/lveronez2/domain-company-intel) |
| **SEC Form D Funding & 8-K Sales Triggers** | Parses official SEC EDGAR Form D XML (funding USD, executives, phones) and Form 8-K events (CEO/CFO changes, M&A) with deduplication. | `$0.004 / record` (`$4/1K`) | [Open Actor](https://apify.com/lveronez2/sec-funding-sales-triggers) |
| **FMCSA DOT Carrier Risk & Insurance Monitor** | Combines 4 official U.S. DOT datasets (Census, Operating Authority, Active Insurance, Revocations) into a `0–100` carrier risk score with change diffs. | `$0.003 / carrier` (`$3/1K`) | [Open Actor](https://apify.com/lveronez2/fmcsa-carrier-risk-monitor) |
| **EPA ECHO Compliance Search & Change Monitor** | Searches U.S. EPA ECHO NPDES permits by company, state, city, ZIP, NAICS, or permit ID and tracks SNC violations, penalties, and before/after diffs. | `$0.005 / permit` (`$5/1K`) | [Open Actor](https://apify.com/lveronez2/epa-facility-change-monitor) |

---

## 1-Minute Setup for AI Coding Agents (MCP)

### Claude Code

Add the **Frontend & AI Engineering Pack** (Design System + Pre-Launch QA + Docs-to-Context):

```bash
claude mcp add --transport http apify-frontend-ai \
  "https://mcp.apify.com?actors=lveronez2/design-system-brand-extractor,lveronez2/prelaunch-website-qa-auditor,lveronez2/docs-to-context-mcp" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

### Cursor / Windsurf / Cline / Claude Desktop (`mcp.json`)

Copy any preset from [`mcp-configs/`](mcp-configs/):

- [`mcp-configs/frontend-ai-pack.mcp.json`](mcp-configs/frontend-ai-pack.mcp.json) — Design System Extractor, Pre-Launch QA Auditor, Docs-to-Context
- [`mcp-configs/b2b-sales-intel-pack.mcp.json`](mcp-configs/b2b-sales-intel-pack.mcp.json) — Domain Intel, SEC Form D/8-K, FMCSA, EPA ECHO
- [`mcp-configs/all-tools.mcp.json`](mcp-configs/all-tools.mcp.json) — All 7 tools together

```json
{
  "mcpServers": {
    "apify-frontend-ai": {
      "url": "https://mcp.apify.com?actors=lveronez2/design-system-brand-extractor,lveronez2/prelaunch-website-qa-auditor,lveronez2/docs-to-context-mcp",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

Example prompts once connected:
- *"Extract the real design system and Tailwind config from `https://stripe.com` and save a `DESIGN.md`."*
- *"Run a pre-launch QA and AI-readiness audit on our staging URL and give me the prioritized fix list."*
- *"Package the official docs at `https://docs.python.org/3/library/json.html` into a 16K-token context pack."*

---

## Ready-to-Import n8n Workflow Templates

Import any JSON file from [`n8n-workflows/`](n8n-workflows/) directly into n8n (**Workflows → Import from File**), set `APIFY_TOKEN` in your n8n environment variables, and run:

| Template | Use Case | File |
|---|---|---|
| **Daily SEC Form D Startup Funding Alerts to Slack** | Monitors newly filed SEC Form D raises (≥$1M) and 8-K triggers daily and posts summaries to Slack. | [`Daily SEC Form D Startup Funding Alerts to Slack.json`](n8n-workflows/Daily%20SEC%20Form%20D%20Startup%20Funding%20Alerts%20to%20Slack.json) |
| **B2B Domain to Company Tech Stack & RDAP Enrichment** | Enriches a list of company domains with tech stack, MX provider, RDAP age, LinkedIn URL, and AI policy, flattened for CRM/Sheets. | [`B2B Domain to Company Tech Stack and RDAP Enrichment.json`](n8n-workflows/B2B%20Domain%20to%20Company%20Tech%20Stack%20and%20RDAP%20Enrichment.json) |
| **Pre-Launch Website QA & AI-Readiness Gate** | Webhook-triggered post-deploy QA check returning launch score (`0–100`), grade, and high/critical blockers. | [`Pre-Launch Website QA and AI-Readiness Gate.json`](n8n-workflows/Pre-Launch%20Website%20QA%20and%20AI-Readiness%20Gate.json) |

---

## Zero-Dependency Python CLI & cURL Starters

Test any Actor from your terminal in 10 seconds (Python 3.9+, standard library only):

```bash
export APIFY_TOKEN="apify_api_..."

# Run built-in fast demo payload
python3 cli/run_actor.py design-system --demo
python3 cli/run_actor.py domain-intel --demo
python3 cli/run_actor.py sec-funding --demo

# Or pass custom JSON input
python3 cli/run_actor.py prelaunch-qa --input '{"url": "https://stripe.com", "check_mobile_viewport": true, "check_ai_readiness": true}'
```

Copy-paste cURL commands for all 7 tools are available in [`examples/curl.sh`](examples/curl.sh).

---

## Reliability & Standards

- All 7 Actors run under Apify **`LIMITED_PERMISSIONS`** (least privilege; no full account access required).
- Flat, schema-validated JSON outputs (`dataset_schema.json` Draft-07) with Console overview tables and 1-click prefilled inputs.
- Monitored daily against live upstream APIs and websites via automated CI watchdogs.

Browse the full portfolio on Apify Store: **[apify.com/lveronez2](https://apify.com/lveronez2)**

## License

MIT — see [`LICENSE`](LICENSE).
