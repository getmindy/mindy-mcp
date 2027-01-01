# The Grounding Contract

The first thing to know before you build on Mindy: **read the `_meta.grounded` flag, when a tool sends it, before you show a result.**

## `_meta.grounded`

Some tools send a machine-readable flag. Others don't, and `get_solicitation_incumbent` uses `_meta.grounded_notice` and `_meta.grounded_incumbent` instead. This is a shortened response from `find_predecessor_award`:

```
{
  "incumbent": { ... },
  "_meta": { "grounded": true, "confidence": "high" }
}
```

- `grounded: true` — the tool returned a result it treats as supported. Individual fields can still be unverified, so read any status fields next to them.
- `grounded: false` — the result is not confirmed. It can mean nothing was found, a lookup timed out, or a result is not corroborated. Read the rest of the response before you tell a user "none found."

## Why it matters for your integration

A confident wrong answer can cost someone a bid, so carry the flag through to your users:

- Check anything a bid depends on against its source.
- `grounded: false` is a clean branch in your code — show that the result is not confirmed, don't paper over it.
- Read the confidence too. `find_predecessor_award` can name one incumbent at medium or low confidence. `match_recompete_sow` returns `no_confident_match` when no single one stands out, with any candidates to review.

## The rule for agents

If you're orchestrating Mindy inside an LLM agent, instruct the model: **when `grounded` is false, say so.** Do not let the model fill the gap with a plausible sentence.
