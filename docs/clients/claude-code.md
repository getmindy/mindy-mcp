# Claude Code

Add Mindy as a remote MCP server:

```bash
claude mcp add --transport http mindy https://mcp.getmindy.ai/mcp
```

The first tool call opens the Mindy sign-in page (`getmindy.ai/oauth/authorize`) in your browser; 100 free credits land on connect.

Verify:

```bash
claude mcp list
```

Then ask Claude Code to call a tool, e.g. *"Use Mindy to find contracts expiring in NAICS 236220 in the next 6 months."*

For CI / non-interactive environments, use an [API key](../authentication.md) instead of the browser flow.
