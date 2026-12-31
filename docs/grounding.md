# The Grounding Contract

The first thing to know before you build on Mindy: **read the `_meta.grounded` flag, when a tool sends it, before you show a result.**

## `_meta.grounded`

Some tools send a machine-readable flag. Others don't, and `get_solicitation_incumbent` uses `grounded_notice` and `grounded_incumbent` instead:

```json
{
  "data": [ ... ],
  "_meta": { "grounded": true }
}
```

- `grounded: true` — the tool returned a result it treats as supported. Individual fields can still be unverified, so read any status fields next to them.
- `grounded: false` — the result is not confirmed. It can mean nothing was found, a lookup timed out, or a result is not corroborated. Read the rest of the response before you tell a user "none found."

## Why it matters for your integration

A confident wrong answer can cost someone a bid, so carry the flag through to your users:

- Check anything a bid depends on against its source.
- `grounded: false` is a clean branch in your code — show that the result is not confirmed, don't paper over it.
- Confidence-bearing tools (e.g. `find_predecessor_award`, `match_recompete_sow`) return an explicit confidence read rather than a false single answer when the signal is ambiguous.

## The rule for agents

If you're orchestrating Mindy inside an LLM agent, instruct the model: **when `grounded` is false, say so.** Do not let the model fill the gap with a plausible sentence.

---

How tool output is checked: [../AUDIT.md](../AUDIT.md).
