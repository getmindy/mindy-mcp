# Credits

Mindy is pay-as-you-go. You pay for calls that complete, usually including a search that finds nothing.

## The rules

- **100 free credits** on first connect — a one-time welcome grant.
- **Metered per call.** Balance is checked, the tool runs, then credits are debited.
- **A call that fails costs 0.** That covers errors, and lookups that came back empty because a source failed or timed out.
- **A real "nothing found" is usually charged.** The lookup ran and that is the answer.

## Pricing — read it live, never transcribe it

Prices are **tiered**. `get_balance` costs 0 credits; the heaviest composite reports sit at the top of the scale.

**Do not rely on a per-tool price written in any static document — including this repo.** Prices change, and a transcribed number is wrong the moment it drifts. Read the current price for any tool from:

- **[getmindy.ai/mcp/tools](https://getmindy.ai/mcp/tools)** — the live tool list
- **`/api/mcp/catalog`** — for programmatic access

## The onboarding hazard worth knowing

The most expensive public tools can cost as much as the welcome grant, so a **single heavy call can consume most or all of a new user's 100-credit welcome grant** — a full market report is a one-call example. If you're building an onboarding flow, signpost the expensive tools and steer new users to cheap discovery calls first, so their first session ends with a result and a balance rather than an empty wallet.

## Refills

Subscribe to a credit plan (monthly or annual) to refill; plans carry a recurring allowance. Manage plans at getmindy.ai. Check your balance any time with `get_balance` — always free.
