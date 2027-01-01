# Credits

Mindy is pay-as-you-go. Most calls that complete are charged, including most that find nothing. A call that fails with an error costs 0. A call that answers that something is missing can still be charged.

## The rules

- **100 credits, once per Mindy account.** They are added when you first sign in to `https://mcp.getmindy.ai/mcp` from an AI app or create your first API key, unless the account already received them at sign-up. Connecting through Mindy's separate ChatGPT address doesn't add them. If you don't have an account yet, the sign-in page sends you to [getmindy.ai/pricing](https://getmindy.ai/pricing) to choose a plan.
- **Metered per call.** Each tool has a listed price.

## Pricing — read it live, never transcribe it

Prices are **tiered**. `get_balance` costs 0 credits; the heaviest composite reports sit at the top of the scale.

**Do not rely on a per-tool price written in any static document — including this repo.** Prices change, and a transcribed number is wrong the moment it drifts. Read the current price for any tool from:

- **[getmindy.ai/mcp/tools](https://getmindy.ai/mcp/tools)** — the live tool list
- **`/api/mcp/catalog`** — for programmatic access

## The onboarding hazard worth knowing

The most expensive public tools can cost as much as the welcome grant, so a **single heavy call can consume most or all of a new user's 100-credit welcome grant** — a full market report is a one-call example. If you're building an onboarding flow, signpost the expensive tools and steer new users to cheap discovery calls first, so their first session ends with a result and a balance rather than an empty wallet.

## Refills

Subscribe to a credit plan (monthly or annual) to refill; plans carry a recurring allowance. Manage plans at getmindy.ai. Check your balance any time with `get_balance` — always free.
