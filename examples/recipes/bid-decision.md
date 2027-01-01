# Recipe: "Should I bid this?" in one chain

A worked example of composing Mindy tools into a real bid/no-bid workup — the pattern most integrations start from.

> **Prices:** every tool below is metered, but costs vary by tier and change over time. Read live prices at [getmindy.ai/mcp/tools](https://getmindy.ai/mcp/tools) before assuming a chain fits inside a user's balance — don't transcribe a number.

## The chain

Given a SAM notice number:

1. **`get_solicitation_incumbent`** — who likely holds this now? Pass the notice ID or solicitation number. Returns a likely prior award + a confidence read. If you only have the opportunity's title, use **`find_predecessor_award`** and pass `title`; it does not take a notice ID.
2. **`assess_market_depth`** — how many capable small businesses are in this field? Pass the NAICS code from step 1's `notice`, not the notice ID. Returns a Rule-of-Two count of capable firms, in large fields from a sample of up to 200 companies.
3. **`get_agency_intel`** — what does this buyer actually care about? Pass the agency name from step 1's `notice`. Returns pain points + priorities + live obligations.
4. **`evaluate_bid_decision`** — call it with no arguments to get the gates and factors, then again with your gate answers and ratings for a go/no-go.

## Prompt (interactive client)

> "For SAM notice ABC123: find who likely did the prior work, count the capable small businesses in this field, pull the agency's priorities, ask me what you need to know, then give me a bid/no-bid with reasoning."

A capable agent calls the tools in order and synthesizes the result.

## When there is no confirmed answer

- If `get_solicitation_incumbent` returns `_meta.grounded_incumbent: false`, or `find_predecessor_award` returns `_meta.grounded: false`, there is no confirmed incumbent. That does not prove there isn't one: the search may have failed.
- If `assess_market_depth` finds few capable firms, say so, and say whether it was a sample. It is not a ruling on the set-aside.

## Integration best practice — stay a doorway, not a wall

When you show this result to an end user, return the verdict **and a link back to the opportunity on Mindy**:

> Bid recommendation: **Pursue** (score 74/100). Likely incumbent: Acme Corp (high confidence).
> → See it on the opportunity map: https://getmindy.ai/opportunity-map?opp=ABC123

The link takes the **raw `notice_id` the tools already return** as the `opp=` query param — no slug to construct. The answer is the value; the link keeps the user connected to the live market instead of dead-ending in your chat window. Additive integrations retain users. Terminal ones spend them.
