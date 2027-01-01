# Authentication

Mindy MCP supports two paths. Use the browser flow for interactive clients; use an API key for anything headless.

## OAuth 2.1 (interactive — the default, live everywhere)

For Claude Desktop, Cursor, Claude Code, Windsurf, Cline, and any MCP client with a human at the keyboard. It's standard MCP, so it is not Claude-specific.

1. Add the server (`https://mcp.getmindy.ai/mcp`) to your client.
2. On the first tool call, the client opens the Mindy sign-in page (`getmindy.ai/oauth/authorize`) in a browser.
3. Sign in. The client receives its token via the standard OAuth 2.1 authorization-code flow with PKCE — nothing to copy or paste.

Starting credits are described on the [credits page](credits.md).

Tokens refresh automatically. If a client ever loses its grant, the next tool call re-triggers the browser sign-in.

## API key (headless / CI / your own agent)

For backend services, queue workers, scheduled jobs, and agents running without a browser.

Keys are live. Generate one at **Account → API keys** (getmindy.ai/mcp/account?section=keys).

1. Sign in and generate a key at **Account → API keys** (getmindy.ai/mcp/account?section=keys).
2. Provide it to the MCP client or your HTTP layer as a bearer credential:

```
Authorization: Bearer <your-mindy-api-key>
```

3. Store it as a secret (environment variable, secrets manager) — never commit it. Treat it like any production credential.

See runnable examples: [Python](../examples/python/quickstart.py) · [TypeScript](../examples/typescript/quickstart.ts).

## Which one do I use?

| Situation | Use |
|---|---|
| Building in Claude Desktop / Cursor / Claude Code | OAuth (browser) |
| A cron job that pulls expiring contracts nightly | API key |
| A customer-facing app calling Mindy server-side | API key |
| Trying it out for the first time | OAuth (browser) |

## Security notes

- An API key acts as your own account. Whoever has it can spend your credits, and read and change what you saved in Mindy. Keep it private, and rotate it immediately if exposed.
- Mindy never asks you to put a key in a URL or query string. Keys go in the `Authorization` header only.
- Report suspected key compromise to `security@getmindy.ai`.
