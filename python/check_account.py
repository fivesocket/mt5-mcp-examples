#!/usr/bin/env python3
"""
Zero-dependency Python example for querying a MetaTrader 5 account from macOS,
Linux, or Windows using FiveSocket's hosted REST API.

Usage:
  export FIVESOCKET_KEY="mt5_live_..."
  export FIVESOCKET_ACCOUNT_ID="demo"   # or your linked MT5 account id
  python3 python/check_account.py
"""
import json
import os
import sys
import urllib.request

API_BASE = os.environ.get("FIVESOCKET_API_BASE", "https://api.fivesocket.com/v1")
API_KEY = os.environ.get("FIVESOCKET_KEY") or os.environ.get("FIVESOCKET_API_KEY")
ACCOUNT_ID = os.environ.get("FIVESOCKET_ACCOUNT_ID", "demo")

if not API_KEY:
    print("Set FIVESOCKET_KEY first (create one at https://app.fivesocket.com).", file=sys.stderr)
    sys.exit(1)


def api_get(path: str) -> dict:
    req = urllib.request.Request(
        f"{API_BASE}{path}",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Accept": "application/json",
            "User-Agent": "fivesocket-mt5-mcp-examples/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=220) as resp:
        if resp.status == 202:
            sys.exit("Account warming up. Retry after " + resp.headers.get("Retry-After", "5") + " seconds.")
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    info = api_get(f"/accounts/{ACCOUNT_ID}/balance")
    positions = api_get(f"/accounts/{ACCOUNT_ID}/positions")

    print(f"Account:   {ACCOUNT_ID}")
    print(f"Balance:   {info.get('balance')} {info.get('currency', '')}".strip())
    print(f"Equity:    {info.get('equity')}")
    print(f"Margin:    {info.get('margin')} (Free: {info.get('marginFree')})")
    open_list = positions["positions"]
    print(f"Positions: {len(open_list)}")
    for pos in open_list[:10]:
        print(f"  - {pos.get('symbol')} {pos.get('side')} vol={pos.get('volume')} profit={pos.get('profit')}")


if __name__ == "__main__":
    main()
