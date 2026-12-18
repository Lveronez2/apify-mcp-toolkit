#!/usr/bin/env python3
"""Zero-dependency CLI runner for Lveronez2 Apify Actors.

Usage:
  export APIFY_TOKEN="apify_api_..."
  python3 cli/run_actor.py design-system --demo
  python3 cli/run_actor.py prelaunch-qa --input '{"url": "https://example.com"}'
"""

import argparse
import json
import os
import sys
import urllib.error
import urllib.request

ACTORS = {
    "design-system": (
        "lveronez2~design-system-brand-extractor",
        {
            "url": "https://example.com",
            "include_tailwind_config": True,
            "include_design_md": True,
            "include_svg_logos": True,
            "capture_screenshot": False,
        },
    ),
    "prelaunch-qa": (
        "lveronez2~prelaunch-website-qa-auditor",
        {
            "url": "https://example.com",
            "check_mobile_viewport": True,
            "check_ai_readiness": True,
        },
    ),
    "docs-to-context": (
        "lveronez2~docs-to-context-mcp",
        {
            "url": "https://example.com",
            "max_pages": 5,
            "max_tokens": 16000,
            "prefer_llms_txt": True,
            "include_code_only_priority": True,
        },
    ),
    "domain-intel": (
        "lveronez2~domain-company-intel",
        {
            "domains": ["stripe.com", "vercel.com"],
            "plan": "free",
            "include": ["tech", "contacts", "linkedin", "dns", "domain_age", "ai_policy"],
        },
    ),
    "sec-funding": (
        "lveronez2~sec-funding-sales-triggers",
        {
            "trigger_sources": ["form_d", "form_8k"],
            "days_back": 7,
            "min_funding_usd": 0,
            "exclude_pooled_funds": False,
            "max_results": 5,
            "watchlist_name": "default",
            "include_seen": True,
            "dry_run": True,
        },
    ),
    "fmcsa-risk": (
        "lveronez2~fmcsa-carrier-risk-monitor",
        {
            "dot_numbers": ["7989", "7358"],
            "watchlist_name": "default",
            "include_unchanged": True,
            "dry_run": True,
        },
    ),
    "epa-compliance": (
        "lveronez2~epa-facility-change-monitor",
        {
            "permit_ids": ["CA0083577"],
            "watchlist_name": "default",
            "include_unchanged": True,
            "dry_run": True,
        },
    ),
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Run any Lveronez2 Apify Actor synchronously and print JSON output.")
    parser.add_argument("actor", choices=sorted(ACTORS.keys()), help="Short name of the Actor to run.")
    parser.add_argument("--input", help="JSON input payload string.")
    parser.add_argument("--demo", action="store_true", help="Use the fast built-in demo input payload.")
    parser.add_argument("--timeout", type=int, default=180, help="HTTP timeout in seconds (default: 180).")
    args = parser.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        print("Error: set APIFY_TOKEN environment variable first.", file=sys.stderr)
        return 1

    actor_slug, demo_payload = ACTORS[args.actor]
    if args.input:
        payload = json.loads(args.input)
    elif args.demo:
        payload = demo_payload
    else:
        print("Error: pass --demo or --input '<json>'.", file=sys.stderr)
        return 1

    url = f"https://api.apify.com/v2/acts/{actor_slug}/run-sync-get-dataset-items"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=args.timeout) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            print(json.dumps(body, indent=2, ensure_ascii=False))
            return 0
    except urllib.error.HTTPError as exc:
        print(f"HTTP {exc.code}: {exc.read().decode('utf-8', errors='replace')}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
