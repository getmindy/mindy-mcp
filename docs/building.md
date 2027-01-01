# Building on Mindy from any platform

Mindy is platform-neutral by design — it's an HTTP MCP endpoint. Anywhere that speaks MCP, or anywhere that can make an authenticated HTTP call, can build on it. This page is the spine for developers embedding Mindy in *their own* product, on *their own* stack.

If you just want to use Mindy interactively inside a client, you don't need this page — see [quickstart.md](quickstart.md).

## Two paths, by how your code runs

| Your context | Auth | Status |
|---|---|---|
| **An MCP client with a human present** — Claude Desktop, Cursor, Windsurf, Cline, Claude Code, any OAuth-capable MCP client | OAuth 2.1 (browser sign-in) | **Live everywhere.** It's standard MCP, so it is not Claude-specific. |
| **Programmatic / headless** — your backend, a cron job, an agent framework with no browser, CI | API key + `Authorization: Bearer` over HTTP | **Live.** Grab a key at Account → API keys (getmindy.ai/mcp/account?section=keys). |

The takeaway: **"any platform" is already true for interactive use** across every MCP client, not just Claude. The API-key path — also live — extends that to pure-backend code with no human in the loop.

## The lifecycle (every integration)

```
connect  →  grant  →  call  →  refill
  │          │         │         │
  │          │         │         └─ credit plans
  │          │         └─ metered per call; see credits.md
  │          └─ 100 credits, once per account; see credits.md
  └─ OAuth (browser) or API key (HTTP)
```

Search and lookup calls stand alone. A few tools save to your account on purpose, such as past performance and market watches.

## Composition patterns

The catalog is primitives; the value is in the chains. Four shapes cover most of what people build:

**Fan-out, then decide** — discovery into per-item analysis.
```
search_sam_opportunities  →  (for each notice_id)  get_solicitation_incumbent  →  evaluate_bid_decision
```
`evaluate_bid_decision` takes your gate answers and factor ratings, not a `notice_id`. Call it with no arguments to get the gates and factors.

**Enrich a known entity** — start with a name, get its award history.
```
lookup_sam_entity  →  get_contractor_award_history
```
Pass the UEI from the first call to the second.

**Document pipeline** — a notice into a checked draft.
```
notice_id  →  extract_compliance_matrix  →  (your draft)  →  scan_proposal_compliance  →  referee_proposal_compliance
```
The last two need both the `requirements` from the first call and the text of your draft: `draft_text` for `scan_proposal_compliance`, `draft` for `referee_proposal_compliance`.

**Guard the expensive tools** — the composite reports sit at the top price tiers, so check first whether you need them.
```
first filter (assess_market_depth)  →  only if worth it  →  generate_market_report (a composite report)
```
Read live prices from [getmindy.ai/mcp/tools](https://getmindy.ai/mcp/tools) before wiring an automated flow — don't assume a number.

Worked end-to-end version with prompts and `grounded: false` handling: [examples/recipes/bid-decision.md](../examples/recipes/bid-decision.md).

## Know which half of the pipeline you're calling

The proposal tools split into **analysis** (requirement harvest, DQ scan, referee) and **drafting** (narrative generation). Both are on the surface. The analysis tools work from a notice or text you pass, and the two draft checks need the list of requirements and your draft. An API key or a browser sign-in acts as your own account, so drafts can use the past performance saved in your Vault. If nothing is saved there, the draft stays general and the past-performance section is a form for you to fill in. Keep the key private. See [concepts.md](concepts.md).

## The house style — build additive, not terminal

This is the one design choice we ask you to copy. When your product surfaces a Mindy answer to an end user, return the answer **and** a link back to the opportunity on Mindy:

> Bid recommendation: **Pursue** (74/100). Likely incumbent: Acme Corp (high confidence).
> → Open it on the map: `https://getmindy.ai/opportunity-map?opp=<notice_id>`

That link takes the raw `notice_id` the tools return as the `opp=` param — no slug construction. A pure in-place answer ends the user's journey in your window. An answer-plus-doorway keeps them connected to the live market — which is better for the contractor (they see the whole picture, not one reply) and better for you (a live source beats a frozen answer). Additive integrations compound; terminal ones don't.

## If the connection fails

Two causes account for most first-connect failures:

- **Wrong transport.** Mindy is **Streamable HTTP** — not stdio. A stdio-configured client won't connect.
- **Wrong endpoint.** Use `https://mcp.getmindy.ai/mcp`. The retired `getmindy.ai/mcp/mcp` form fails specifically at the OAuth handshake, because the metadata resource must match byte-for-byte.

## Handling `grounded: false`

A tool can return `_meta.grounded: false`. It can mean nothing was found, a lookup timed out, or a result is not corroborated. Show that to your user:

- `find_predecessor_award` takes the opportunity's `title`, plus NAICS and agency if you have them. It needs the title to search, and it does not take a `notice_id`. With a `notice_id`, use `get_solicitation_incumbent`.
- `find_predecessor_award` grounded:false → no confirmed incumbent. That does not prove there isn't one: the search may have failed.

Never let a downstream model paper over a `false` with a plausible sentence. → [grounding.md](grounding.md)

---

**Next:** [Authentication](authentication.md) · [Examples](../examples) · [Tool catalog](tools.md)
