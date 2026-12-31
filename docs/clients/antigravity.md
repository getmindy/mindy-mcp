# Mindy in Google Antigravity

You need a Mindy account first. If you don't have one, start at [getmindy.ai/pricing](https://getmindy.ai/pricing).

Download this repo, then install the plugin folder:

```bash
git clone https://github.com/getmindy/mindy-mcp
agy plugin install ./mindy-mcp/plugins/mindy
```

Then sign in to Mindy: in the app, open **Plugins → Installed** and choose **Authenticate**. In the terminal, run `/mcp` inside `agy`.

The plugin contains skills and one remote server, `https://mcp.getmindy.ai/mcp`. It runs no hooks and no local commands.

## Without the plugin

To use only the tools, add this to `~/.gemini/config/mcp_config.json`:

```json
{
  "mcpServers": {
    "mindy": {
      "serverUrl": "https://mcp.getmindy.ai/mcp"
    }
  }
}
```
