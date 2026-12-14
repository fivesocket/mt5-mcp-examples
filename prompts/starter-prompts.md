# 15 Starter Prompts for MT5 + Claude / ChatGPT

Once connected to FiveSocket (`https://api.fivesocket.com/mcp/read`), try these read-only prompts:

### Account & Risk Monitoring
1. *"What is my current MT5 balance, equity, floating P&L, and margin level?"*
2. *"List all open positions with entry price, stop loss, take profit, and current R-multiple."*
3. *"How close am I to a 5% daily drawdown limit or 10% max drawdown limit right now?"*
4. *"Check if any open position is missing a stop loss."*

### Trade Review & Journaling
5. *"Summarize my closed trades over the last 7 days: win rate, profit factor, average winner vs. average loser, and net P&L after commissions and swap."*
6. *"Which symbol lost me the most money this month, and what time of day did those losses happen?"*
7. *"Did I take any revenge trades (re-entering within 15 minutes of a loss with larger size) over the last 30 days?"*
8. *"Compare my trading results during London session vs. New York session this month."*

### Market Data & Backtesting
9. *"Fetch the last 200 H1 candles for XAUUSD from my broker and summarize the current range and ATR."*
10. *"Run a bar-based backtest of a 20/50 EMA crossover on EURUSD H1 over the last 90 days using my broker's candle data."*
11. *"Compare EURUSD and GBPUSD average spreads and symbol specifications on my broker."*
12. *"Pull the 1-minute candles around my largest winning trade this week and tell me how much of the favorable move I captured."*

### Prop-Firm Guardrails
13. *"Check my current open risk against FTMO daily drawdown rules."*
14. *"If I risk 0.5% of my account on XAUUSD with a $12 stop loss, what lot size should I use based on my broker's contract size?"*
15. *"Summarize my daily P&L calendar for the past 14 trading days and flag any days where I exceeded 3 trades."*
