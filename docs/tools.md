# Tool Catalog

> **The authoritative catalog is live, not this file.**
> **[getmindy.ai/mcp/tools](https://getmindy.ai/mcp/tools)** is generated from the live tool list. For programmatic use, read **`/api/mcp/catalog`** (public, no auth, edge-cached ~1h) — it returns the current tools with their prices, so you never have to trust a number typed into a doc.
>
> The overview below is an **orientation map of the shape** — what kinds of tools exist and how they group. Example tool names are included **only where verified against the live catalog**; everywhere else, the sentence points you at the live list rather than risk a plausible-but-wrong name. Apart from the free `get_balance`, it carries **no per-tool prices** — those move, so read them live.

Tool responses can carry a `_meta.grounded` flag. See [grounding.md](grounding.md).

---

## The shape of the catalog

**Opportunity Discovery — *find the work***
Open, upcoming, and expiring federal work. Verified tools: `search_sam_opportunities`, `get_expiring_contracts`, `get_agency_forecasts`. More in this group at the live catalog.

**Competitive Intelligence — *size up the field***
Who likely holds it now, who else can do it, how strong they are. Verified tool: `get_contractor_profile`. This group also includes the incumbent-lookup for a pasted SAM notice number, and contractor award history — see the live catalog for exact names.

**Market, Pricing & Positioning — *shape the bid***
Labor rates, counts of capable small businesses in a field (in large fields, from a sample of up to 200 companies), keyword/market coverage, and the vocabulary buyers use. Tool names at the live catalog.

**Agency & Award Intelligence — *know the buyer***
Agency priorities and pain points, sub-agency spending, small-business goaling, and per-award detail. Tool names at the live catalog.

**Contacts & Events — *who to talk to, where to show up***
Named POCs at a buying office, industry days and matchmaking, and the recurring event calendar. Tool names at the live catalog.

**Proposal Pipeline — *decide → build → de-risk***
Splits in two. **Analysis** (verified: `extract_compliance_matrix`; plus bid decision, DQ scan, referee) works from the notice, text or ratings you pass. **Drafting** (verified: `draft_proposal`, plus a section drafter) generates the narrative — drafts can use the past performance saved in your own account's Vault, and stay general if nothing is saved there, with a past-performance form for you to fill in.

**Solicitation Documents — *get the docs out***
Verified tool: `get_solicitation_documents` (SOW/PWS + attachments as signed URLs).

**Combinations & Reports — *one-shot workups***
Composite tools that chain several primitives in one call — these sit at the top price tiers, so budget for them. Tool names and prices at the live catalog.

**Curated Rosters**
Small-business contacts at primes (`get_sblo_contact`) and at agencies (`lookup_federal_osbp`). Confirm a contact before you rely on it.

**Account**
`get_balance` — your live balance. It costs 0 credits.

---

*This map is orientation only. The live, authoritative, correctly-priced list is [getmindy.ai/mcp/tools](https://getmindy.ai/mcp/tools) · `/api/mcp/catalog`.*
