/**
 * Zero-dependency TypeScript example (Node 22+, Bun, or Deno) for querying
 * a MetaTrader 5 account over HTTPS using FiveSocket's REST API.
 *
 * Usage:
 *   FIVESOCKET_API_KEY="fs_live_..." FIVESOCKET_ACCOUNT_ID="demo" npx tsx typescript/check_account.ts
 */

const API_BASE = process.env.FIVESOCKET_API_BASE ?? "https://api.fivesocket.com/v1";
const API_KEY = process.env.FIVESOCKET_API_KEY;
const ACCOUNT_ID = process.env.FIVESOCKET_ACCOUNT_ID ?? "demo";

if (!API_KEY) {
  console.error("Set FIVESOCKET_API_KEY first (create one at https://app.fivesocket.com).");
  process.exit(1);
}

async function apiGet<T>(path: string): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: {
      Authorization: `Bearer ${API_KEY}`,
      Accept: "application/json",
    },
  });
  if (!res.ok) {
    throw new Error(`HTTP ${res.status} on ${path}: ${await res.text()}`);
  }
  return (await res.json()) as T;
}

async function main() {
  const info = await apiGet<Record<string, unknown>>(`/accounts/${ACCOUNT_ID}/info`);
  const positions = await apiGet<{ positions?: Array<Record<string, unknown>> }>(
    `/accounts/${ACCOUNT_ID}/positions`,
  );

  console.log({
    accountId: ACCOUNT_ID,
    balance: info.balance,
    equity: info.equity,
    currency: info.currency,
    openPositions: positions.positions?.length ?? 0,
  });
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
