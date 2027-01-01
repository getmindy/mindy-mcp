# Quickstart

Get from zero to your first grounded federal-data call in about three minutes. This is the *interactive* path — using Mindy inside a client.

> **Building Mindy into your own product?** Start with [concepts.md](concepts.md) then [building.md](building.md) instead — this page is for hands-on use, that path is for integration.

## 1. Add the server to your client

Any MCP client that supports **remote (HTTP) servers** works. Configuration is the same shape everywhere — a name and the endpoint:

```json
{
  "mcpServers": {
    "mindy": {
      "url": "https://mcp.getmindy.ai/mcp"
    }
  }
}
```

Per-client instructions (where the config file lives, how to enable it):

- [Claude Desktop](clients/claude-desktop.md)
- [Cursor](clients/cursor.md)
- [Claude Code](clients/claude-code.md)
- [OpenAI & Windsurf](clients/openai-windsurf.md)

## 2. Sign in

The first time your client calls a Mindy tool, it opens a browser to the Mindy sign-in page (`getmindy.ai/oauth/authorize`). Sign in once. If you don't have an account yet, that page sends you to [getmindy.ai/pricing](https://getmindy.ai/pricing) to start one. What credits you begin with is on the [credits page](credits.md).

No key to copy, no secret to store. (For headless/CI where there's no browser, use an [API key](authentication.md) instead.)

## 3. Call a tool

Ask your agent something a contractor would ask. For example:

> "Search SAM for open IT staffing opportunities set aside for small business."

That routes to `search_sam_opportunities` and returns live, currently-open solicitations. Its price is on the [live tool list](https://getmindy.ai/mcp/tools).

Try a chain next:

> "For notice ABC123 — who likely did the prior work, and how many capable small businesses are in this field?"

That's `get_solicitation_incumbent` + `assess_market_depth` — the start of a real bid/no-bid workup. See [examples/recipes/bid-decision.md](../examples/recipes/bid-decision.md) for the full pattern.

## 4. Check what you spent

`get_balance` is always free. Ask "what's my Mindy credit balance?" any time.

---

**Next:** [Authentication](authentication.md) · [Tool catalog](tools.md) · [Credits](credits.md) · [Grounding contract](grounding.md)
