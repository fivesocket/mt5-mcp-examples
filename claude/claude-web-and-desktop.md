# Connect MetaTrader 5 (MT5) to Claude (Web, Desktop, iOS & Android)

## Option 1 — One-Click Read-Only (Official Claude Directory)
1. Sign up free at [app.fivesocket.com](https://app.fivesocket.com) (7 days or 100 calls free, no card required — or enable the built-in `demo` account).
2. Link your MT5 account using your **MT5 Investor (read-only) password** (recommended for analytics).
3. Open [claude.ai/directory/fivesocket-mt5](https://claude.ai/directory/fivesocket-mt5) or go to **Settings → Connectors** in Claude and click **Connect** on **FiveSocket MT5**.
4. Approve the OAuth sign-in in your browser. Connectors sync automatically across `claude.ai`, Claude Desktop, iOS, and Android.

## Option 2 — Custom Connector (Read-Only or Trading-Enabled)
1. In Claude, open **Settings → Connectors → Add custom connector**.
2. Name: `FiveSocket MT5`
3. Remote MCP Server URL:
   - Read-only: `https://api.fivesocket.com/mcp/read`
   - Full (trade execution remains OFF until you explicitly enable it per account): `https://api.fivesocket.com/mcp`
4. Complete the OAuth sign-in flow and ask Claude: *"What is my current MT5 balance and open drawdown?"*
