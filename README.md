# FiveSocket MT5 MCP & REST API Examples (Claude, ChatGPT, Cursor, Python, TypeScript)

For REST calls from your own code, see the [MT5 REST API](https://fivesocket.com/mt5-rest-api) and the [REST examples](https://github.com/fivesocket/mt5-rest-api-examples).

Ready-to-use configurations, starter prompts, and runnable code examples for connecting **MetaTrader 5 (MT5)** to **Claude (`claude.ai`, Claude Desktop, Claude Code)**, **ChatGPT (Web & Apps/Connectors)**, **Cursor**, **VS Code**, **Python**, and **TypeScript** using the hosted **FiveSocket MT5 MCP server** and REST API.

- **Hosted MCP Server (Full / OAuth):** `https://api.fivesocket.com/mcp`
- **Hosted MCP Server (Read-Only):** `https://api.fivesocket.com/mcp/read`
- **REST API Base:** `https://api.fivesocket.com/v1`
- **Free to start:** Eligible workspaces can link one MT5 account for **7 days or 100 calls free, whichever comes first** (no credit card required). Anyone can start on the built-in read-only `demo` account. Paid plans start at **$9.99/mo** ([fivesocket.com/pricing](https://fivesocket.com/pricing)).
- **Operated by:** Lalian Limited (registered in England & Wales, Company No. 13150614) · [Security & Trust](https://fivesocket.com/security) · [Live Status](https://api.fivesocket.com/ready)

---

## Why Hosted MT5 MCP vs. Local / Built-In MT5 MCP?

MetaTrader 5 Build 6060+ includes a local built-in MCP server, and several open-source Python bridges wrap MetaQuotes' Windows library. Those work well on a local Windows PC with MT5 open, but they cannot be reached from `claude.ai`, `chatgpt.com`, macOS, Linux, or mobile apps without running and exposing a 24/7 Windows VPS.

| Capability | MT5 Native Local MCP / Python Bridges | FiveSocket Hosted MT5 MCP |
| :--- | :--- | :--- |
| Works on macOS, Linux, iOS, Android | No (requires Windows + open MT5) | **Yes** |
| Works in `claude.ai` web & `chatgpt.com` web | No (localhost only) | **Yes** (hosted HTTPS + OAuth PKCE) |
| Requires Windows PC or VPS running 24/7 | Yes | **No** |
| Broker-enforced read-only mode | Terminal setting | **Yes** (MT5 Investor Password + `/mcp/read`) |
| Live trading off by default | Depends | **Yes** (explicit opt-in, symbol allowlist, max volume cap) |
| Prop-firm drawdown guard & bar backtests | No | **Yes** (FTMO, FundedNext, The5ers presets + custom rules) |

---

## Quick Setup by Client

| Client | Guide / Config |
| :--- | :--- |
| **Claude (`claude.ai`, Desktop, Mobile)** | [`claude/claude-web-and-desktop.md`](claude/claude-web-and-desktop.md) |
| **Claude Code (CLI)** | [`claude/claude-code.sh`](claude/claude-code.sh) |
| **ChatGPT (Web / Developer Mode)** | [`chatgpt/setup.md`](chatgpt/setup.md) |
| **Cursor** | [`cursor/mcp-readonly.json`](cursor/mcp-readonly.json) · [`cursor/mcp.json`](cursor/mcp.json) |
| **VS Code** | [`vscode/mcp.json`](vscode/mcp.json) |
| **Python (macOS / Linux / Windows)** | [`python/check_account.py`](python/check_account.py) |
| **TypeScript (Node 22+ / Bun / Deno)** | [`typescript/check_account.ts`](typescript/check_account.ts) |
| **Starter AI Prompts (15 examples)** | [`prompts/starter-prompts.md`](prompts/starter-prompts.md) |

---

## Security & Safe Onboarding Checklist

1. **Try the built-in `demo` account first** at [app.fivesocket.com/demo](https://app.fivesocket.com/demo) — zero broker credentials required.
2. **Use your MT5 Investor (read-only) password** for journaling, analytics, and drawdown monitoring so your broker's server rejects any order attempt.
3. **Never paste broker passwords into AI prompts or local JSON files.** FiveSocket uses OAuth PKCE; your AI assistant only sees a revocable token, never your MT5 password.
4. **Live trading is disabled by default.** Enable it only per-account when needed, with symbol allowlists and max volume limits.
5. **Prop firm accounts:** Review your prop firm's policy on third-party cloud logins / IP consistency before connecting a funded execution account.

Full security architecture & trust details: [fivesocket.com/security](https://fivesocket.com/security) · [docs.fivesocket.com](https://docs.fivesocket.com)
