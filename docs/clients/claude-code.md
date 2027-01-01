# Claude Code

Install the plugin, which connects Mindy and adds guided jobs for finding work, reading a solicitation, researching a buyer or a company, and deciding whether to bid:

```bash
claude plugin marketplace add getmindy/mindy-mcp
claude plugin install mindy@getmindy
```

Then start Claude Code, run `/mcp`, choose Mindy, and sign in.

Or add only the server:

```bash
claude mcp add --transport http mindy https://mcp.getmindy.ai/mcp
```

The first tool call opens the Mindy sign-in page (`getmindy.ai/oauth/authorize`) in your browser; you get [100 credits, once per Mindy account](../credits.md).

Verify:

```bash
claude mcp list
```

Then ask Claude Code to call a tool, e.g. *"Use Mindy to find contracts expiring in NAICS 236220 in the next 6 months."*

For CI / non-interactive environments, use an [API key](../authentication.md) instead of the browser flow.
