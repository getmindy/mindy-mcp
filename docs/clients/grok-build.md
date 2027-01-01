# Mindy in Grok Build and Grok

You need a Mindy account first. If you don't have one, start at [getmindy.ai/pricing](https://getmindy.ai/pricing).

## Grok Build in the terminal

```bash
grok plugin install 'getmindy/mindy-mcp#plugins/mindy' --trust
```

`--trust` lets the plugin's MCP server load. The plugin runs no hooks and no local commands: it contains skills and one remote server, `https://mcp.getmindy.ai/mcp`.

Then sign in to Mindy. Start `grok`, type `/mcps`, select **mindy** and press `i`. Your browser opens so you can sign in. It also opens the first time Grok uses a Mindy tool.

To check the connection, run `grok mcp doctor mindy`.

These steps follow xAI's guides to [plugins](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/09-plugins.md) and [MCP servers](https://docs.grok.com/build/features/mcp-servers). We ran the install and the check on Grok Build 1.0.122, not yet on version 2.

## Grok Build desktop app

Copy the `plugins/mindy` folder to `~/.cursor/plugins/local/mindy` (the app still uses its older folder name), then restart it. Open **Customize** to confirm Mindy is there, and sign in to Mindy when the app asks. The tools don't work until you do. On Enterprise, an admin has to allow local plugins first.

These steps come from [xAI's plugin guide](https://docs.grok.com/build/agents-window/plugins). We haven't tested Mindy in the desktop app yet.

## Grok chat

Grok chat doesn't load plugins. At [grok.com/connectors](https://grok.com/connectors), choose **New Connector**, then **Custom**, enter `https://mcp.getmindy.ai/mcp` and sign in. On Business and Enterprise plans, a team admin has to add the connector first.
