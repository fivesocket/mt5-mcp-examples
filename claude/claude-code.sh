#!/usr/bin/env bash
# Add FiveSocket hosted MT5 MCP server to Claude Code

# Recommended: Read-only endpoint (balance, equity, positions, history, candles, backtests)
claude mcp add --transport http fivesocket-read https://api.fivesocket.com/mcp/read

# Optional: Full endpoint (includes gated order execution when explicitly enabled in FiveSocket)
# claude mcp add --transport http fivesocket https://api.fivesocket.com/mcp

echo "Added FiveSocket MCP server. Run /mcp inside Claude Code to sign in with OAuth."
