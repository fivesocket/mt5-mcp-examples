# Connect MetaTrader 5 (MT5) to ChatGPT

FiveSocket provides a hosted remote MCP server with OAuth PKCE that works directly with **ChatGPT on the web** without needing a Windows PC or local proxy.

## Setup Steps
1. Create a free account at [app.fivesocket.com](https://app.fivesocket.com) (`7 days or 100 calls free`, no card required) and either enable the built-in read-only `demo` account or link an MT5 account with your **MT5 Investor (read-only) password**.
2. In ChatGPT, go to **Settings → Apps & Connectors → Advanced** and enable **Developer mode** (availability depends on your ChatGPT plan / workspace settings).
3. Go back to **Apps & Connectors → Create**:
   - **Name:** `FiveSocket MT5`
   - **MCP Server URL:** `https://api.fivesocket.com/mcp/read` *(read-only)* or `https://api.fivesocket.com/mcp` *(full)*
   - **Authentication:** `OAuth`
4. Sign in to FiveSocket when prompted and review the requested scopes.
5. Start a chat and ask: *"Show my open MT5 positions and summarize my closed trades from the last 7 days."*

Full guide: [fivesocket.com/connect-mt5-to-chatgpt](https://fivesocket.com/connect-mt5-to-chatgpt)
