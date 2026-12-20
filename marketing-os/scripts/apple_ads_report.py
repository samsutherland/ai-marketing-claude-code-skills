#!/usr/local/bin/python3
"""apple_ads_report.py — read-only Apple Ads campaign numbers via Apple's free Ads API.

Usage:
    /usr/local/bin/python3 marketing-os/scripts/apple_ads_report.py --start 2026-12-13 --end 2026-12-19
    ... --json            print raw JSON rows instead of a table
    ... --check           only test that the credentials work and list the orgs

Credentials live outside the repo in ~/.config/streeka/apple-ads/:
    private-key.pem   EC P-256 private key (never commit, never share)
    config.json       {"client_id": "...", "team_id": "...", "key_id": "...", "org_id": "optional"}

client_id, team_id and key_id come from Apple Ads > Account Settings > API after the
public key is uploaded for an API user. org_id is filled in automatically on first run
if the API user can see exactly one organisation.

This script only reads. It never creates, edits or pauses anything.
"""

import argparse
import json
import sys
import time
from pathlib import Path

try:
    import jwt  # PyJWT
    import requests
except ImportError:
    sys.exit("ERROR: needs PyJWT, cryptography and requests. Run with /usr/local/bin/python3.")

CONFIG_DIR = Path.home() / ".config" / "streeka" / "apple-ads"
KEY_PATH = CONFIG_DIR / "private-key.pem"
CONFIG_PATH = CONFIG_DIR / "config.json"
TOKEN_URL = "https://appleid.apple.com/auth/oauth2/token"
API = "https://api.searchads.apple.com/api/v5"


def load_config():
    if not CONFIG_PATH.exists() or not KEY_PATH.exists():
        sys.exit(f"ERROR: missing {CONFIG_PATH} or {KEY_PATH}. See the setup notes in this file.")
    cfg = json.loads(CONFIG_PATH.read_text())
    missing = [k for k in ("client_id", "team_id", "key_id") if not cfg.get(k)]
    if missing:
        sys.exit(f"ERROR: {CONFIG_PATH} is missing {', '.join(missing)}.")
    return cfg


def access_token(cfg):
    now = int(time.time())
    client_secret = jwt.encode(
        {
            "sub": cfg["client_id"],
            "aud": "https://appleid.apple.com",
            "iat": now,
            "exp": now + 3600,
            "iss": cfg["team_id"],
        },
        KEY_PATH.read_text(),
        algorithm="ES256",
        headers={"kid": cfg["key_id"]},
    )
    r = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "client_credentials",
            "client_id": cfg["client_id"],
            "client_secret": client_secret,
            "scope": "searchadsorg",
        },
        timeout=30,
    )
    if r.status_code != 200:
        sys.exit(f"ERROR: Apple sign-in failed ({r.status_code}): {r.text[:300]}")
    return r.json()["access_token"]


def get_org_id(cfg, token):
    if cfg.get("org_id"):
        return str(cfg["org_id"])
    r = requests.get(f"{API}/acls", headers={"Authorization": f"Bearer {token}"}, timeout=30)
    r.raise_for_status()
    orgs = r.json().get("data", [])
    if len(orgs) != 1:
        names = [(o.get("orgId"), o.get("orgName")) for o in orgs]
        sys.exit(f"ERROR: found {len(orgs)} organisations {names}; set org_id in {CONFIG_PATH}.")
    cfg["org_id"] = str(orgs[0]["orgId"])
    CONFIG_PATH.write_text(json.dumps(cfg, indent=2))
    return cfg["org_id"]


def num(d, *keys):
    """First present metric among keys; money objects become floats."""
    for k in keys:
        v = d.get(k)
        if v is None:
            continue
        if isinstance(v, dict):
            return float(v.get("amount", 0)), v.get("currency")
        return float(v), None
    return None, None


def campaign_report(token, org_id, start, end):
    body = {
        "startTime": start,
        "endTime": end,
        "selector": {
            "orderBy": [{"field": "countryOrRegion", "sortOrder": "ASCENDING"}],
            "pagination": {"offset": 0, "limit": 1000},
        },
        "returnRowTotals": True,
        "returnRecordsWithNoMetrics": True,
        "returnGrandTotals": True,
    }
    r = requests.post(
        f"{API}/reports/campaigns",
        headers={
            "Authorization": f"Bearer {token}",
            "X-AP-Context": f"orgId={org_id}",
            "Content-Type": "application/json",
        },
        json=body,
        timeout=60,
    )
    if r.status_code != 200:
        sys.exit(f"ERROR: campaign report failed ({r.status_code}): {r.text[:500]}")
    rows = r.json()["data"]["reportingDataResponse"].get("row", [])
    out = []
    for row in rows:
        meta, tot = row.get("metadata", {}), row.get("total", {})
        spend, cur = num(tot, "localSpend")
        budget, _ = num(meta, "dailyBudget")
        installs, _ = num(tot, "totalInstalls", "installs")
        if installs is None:
            tap, _ = num(tot, "tapInstalls")
            view, _ = num(tot, "viewInstalls")
            installs = (tap or 0) + (view or 0) if (tap is not None or view is not None) else None
        out.append({
            "campaign": meta.get("campaignName"),
            "status": meta.get("displayStatus") or meta.get("campaignStatus"),
            "daily_budget": budget,
            "currency": cur,
            "spend": spend,
            "impressions": num(tot, "impressions")[0],
            "taps": num(tot, "taps")[0],
            "installs": installs,
            "cost_per_install": round(spend / installs, 2) if spend and installs else None,
            "metric_keys": sorted(tot.keys()),
        })
    return out


def main():
    p = argparse.ArgumentParser(description="Read-only Apple Ads campaign report")
    p.add_argument("--start", help="YYYY-MM-DD, inclusive")
    p.add_argument("--end", help="YYYY-MM-DD, inclusive")
    p.add_argument("--json", action="store_true")
    p.add_argument("--check", action="store_true")
    a = p.parse_args()

    cfg = load_config()
    token = access_token(cfg)
    org_id = get_org_id(cfg, token)
    if a.check:
        print(f"OK: signed in, organisation {org_id}")
        return
    if not (a.start and a.end):
        p.error("--start and --end are required")

    rows = campaign_report(token, org_id, a.start, a.end)
    if a.json:
        print(json.dumps(rows, indent=2))
        return
    print(f"Apple Ads {a.start} to {a.end} (org {org_id})")
    print("| Campaign | Status | Daily budget | Spend | Impressions | Taps | Installs | Cost per install |")
    print("|---|---|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['campaign']} | {r['status']} | {r['daily_budget']} | {r['spend']} {r['currency'] or ''} | "
              f"{r['impressions']} | {r['taps']} | {r['installs']} | {r['cost_per_install']} |")


if __name__ == "__main__":
    main()
