# Mindy in Grok Build and Grok

## Grok Build in the terminal

```bash
grok plugin install 'getmindy/mindy-mcp#plugins/mindy' --trust
grok mcp login mindy
```

`--trust` lets the plugin's MCP server load. The plugin runs no hooks and no local commands: it contains skills and one remote server, `https://mcp.getmindy.ai/mcp`. The second command opens a browser so you can sign in to Mindy.

Check it with `grok mcp doctor mindy`, or list the tools with `grok mcp list-tools mindy`.

## Grok Build desktop app

Copy the `plugins/mindy` folder to `~/.cursor/plugins/local/mindy` (the app still uses its older folder name), then restart it. Open **Customize** to confirm Mindy is there, and sign in when it asks.

## Grok chat

Grok chat doesn't load plugins. At [grok.com/connectors](https://grok.com/connectors), choose **New Connector**, then **Custom**, enter `https://mcp.getmindy.ai/mcp` and sign in. On Business and Enterprise plans, a team admin has to add the connector first.
