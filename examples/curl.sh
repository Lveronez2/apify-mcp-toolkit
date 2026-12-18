#!/usr/bin/env bash
# Copy-paste cURL examples for all 7 live Apify Actors.
# Requires: export APIFY_TOKEN="apify_api_..."
set -euo pipefail

: "${APIFY_TOKEN:?Set APIFY_TOKEN first}"

# 1. Design System & Brand Tokens Extractor
curl -sS -X POST "https://api.apify.com/v2/acts/lveronez2~design-system-brand-extractor/run-sync-get-dataset-items" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "include_tailwind_config": true, "include_design_md": true, "include_svg_logos": true, "capture_screenshot": false}'

# 2. Pre-Launch Website QA & AI-Readiness Auditor
curl -sS -X POST "https://api.apify.com/v2/acts/lveronez2~prelaunch-website-qa-auditor/run-sync-get-dataset-items" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "check_mobile_viewport": true, "check_ai_readiness": true}'

# 3. Docs-to-Context & llms.txt Packager
curl -sS -X POST "https://api.apify.com/v2/acts/lveronez2~docs-to-context-mcp/run-sync-get-dataset-items" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com", "max_pages": 5, "max_tokens": 16000, "prefer_llms_txt": true}'

# 4. Domain to Company Intelligence (free 25-domain plan)
curl -sS -X POST "https://api.apify.com/v2/acts/lveronez2~domain-company-intel/run-sync-get-dataset-items" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"domains": ["stripe.com", "vercel.com"], "plan": "free", "include": ["tech", "contacts", "linkedin", "dns", "domain_age", "ai_policy"]}'

# 5. SEC Form D Funding & 8-K Sales Triggers
curl -sS -X POST "https://api.apify.com/v2/acts/lveronez2~sec-funding-sales-triggers/run-sync-get-dataset-items" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"trigger_sources": ["form_d", "form_8k"], "days_back": 7, "max_results": 5, "dry_run": true}'

# 6. FMCSA DOT Carrier Risk & Insurance Monitor
curl -sS -X POST "https://api.apify.com/v2/acts/lveronez2~fmcsa-carrier-risk-monitor/run-sync-get-dataset-items" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"dot_numbers": ["7989", "7358"], "include_unchanged": true, "dry_run": true}'

# 7. EPA ECHO Compliance Search & Change Monitor
curl -sS -X POST "https://api.apify.com/v2/acts/lveronez2~epa-facility-change-monitor/run-sync-get-dataset-items" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"permit_ids": ["CA0083577"], "include_unchanged": true, "dry_run": true}'
