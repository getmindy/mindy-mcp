# Mindy

Research U.S. federal contracts from a conversation. Ask in plain English what you sell, paste a solicitation number, or name an agency or a company. Mindy looks it up in federal contracting data and your assistant explains what it found.

Mindy is made by GovCon Giants. It is not a government service.

## What you can ask

- "I run a commercial cleaning company in Florida. What federal work is out there?"
- "Read solicitation [number] and tell me what I have to submit."
- "Which parts of the Department of Homeland Security spend the most on contracts, and how much do small businesses win?"
- "Who are Leidos' biggest federal customers?"
- "Should I bid on this one?"

## What's inside

The plugin connects to Mindy's server and adds five guided jobs:

| Job | What it does |
|---|---|
| `find-contracts` | Looks for open notices, contracts ending soon, and planned purchases |
| `review-solicitation` | Reads a notice and its attachments: what it asks for, what is due, and a possible past award for the same work |
| `research-agency` | Shows an agency's priorities, which parts of it spend on contracts, what it plans to buy, and who to contact |
| `research-contractor` | Shows a company's federal awards, customers and registration |
| `bid-or-no-bid` | Works through a bid decision with you, one check at a time |

There are no scripts or hooks, and nothing runs on your computer.

## Set up

1. Install the plugin. For Claude Code, run `claude plugin marketplace add getmindy/mindy-mcp`, then `claude plugin install mindy@getmindy`.
2. Connect Mindy when asked. A browser window opens where you sign in to Mindy and approve the connection. If you don't have an account yet, start at [getmindy.ai/pricing](https://getmindy.ai/pricing).
3. Ask a question.

## Cost

You need a Mindy account. Most lookups use Mindy credits, and the assistant should ask you before it runs the most expensive ones. Asking for your credit balance is free. Current prices are at [getmindy.ai/mcp/tools](https://getmindy.ai/mcp/tools).

## Your data

- Your assistant sends Mindy the details a lookup needs, such as a search phrase, a solicitation number, or a company name. It goes to `mcp.getmindy.ai`.
- Mindy keeps a record of each lookup for billing: which one, when, and what it cost. It can also keep what was looked up, such as search words and agency or company names, in your search history.
- A few Mindy tools save something to your Mindy account, such as a scheduled search, a past project or a market report. The guided jobs ask before using one of those.
- The plugin itself stores nothing.

Privacy policy: [getmindy.ai/privacy](https://getmindy.ai/privacy). Terms: [getmindy.ai/terms](https://getmindy.ai/terms).

## Check before you rely on it

Federal records have gaps and errors, and an AI assistant can misread them. Mindy can suggest who did similar work before, and that is sometimes the wrong company. It does not confirm who holds a contract now. Ask the contracting office. Check deadlines, requirements and contacts against the official notice on SAM.gov before you bid.

## Help

[getmindy.ai/support](https://getmindy.ai/support) or support@getmindy.ai
