# Concepts — the Mindy mental model

Read this once and the whole catalog makes sense. The goal here isn't the API — it's the *model*, so you can build chains the examples don't spell out.

## What Mindy actually is

A **metered intelligence layer over federal-contracting data.** Not a database you query with SQL. Not a chatbot. A set of composable, grounded tools: you bring an agent (or plain HTTP), Mindy brings the data *and* the domain logic on top of it.

Mindy returns records and, in some tools, a reading of them, such as a labor-rate range or a score based on your answers. Check that reading against the record. It is not proof of who holds the contract now, not a ruling that the Rule of Two is met, and not the price you should charge.

## The objects you'll work with

Everything in the catalog operates on a handful of federal-contracting primitives. Learn these and tool selection becomes obvious.

- **Opportunity / `notice_id`** — an open solicitation. The `notice_id` is the **join key** across many tools: pass it to `get_solicitation_documents`, `extract_compliance_matrix`, `get_solicitation_incumbent`. `find_predecessor_award` is different: it takes the opportunity's title, not a `notice_id`. If you have a notice_id, most of the pipeline opens up.
- **Contractor / recipient** — a firm that wins federal work, keyed by name or UEI. `get_contractor_profile` takes the company name only; `get_contractor_award_history` takes a name or a UEI.
- **Agency / buying office** — the buyer. **DoDAAC-anchored**, so a sub-agency (a USACE district, DARPA) resolves to *its* activity, not the whole department's firehose. This is why `search_agency_opps_by_office` returns something usable instead of 295 results.
- **Award / PIID** — one specific contract. `get_award_detail` is the microscope.
- **NAICS / PSC** — the market codes. **Important quirk:** NAICS is *not* a clean partition of the market. A single "obvious" code is often only ~28% of the real spend (that's what `get_keyword_coverage` exists to reveal).
- **Set-aside** — SB / 8(a) / SDVOSB / WOSB / HUBZone. The eligibility lens on almost everything.

## Three properties that shape how you build

**1. Grounded flag.** Responses can carry `_meta.grounded`. `false` means the result is not confirmed. It can mean nothing was found, a lookup timed out, or a result is not corroborated. Treat it as its own branch in your code, and if an LLM sits downstream, instruct it to say so. → [grounding.md](grounding.md)

**2. Metered per call.** Prices are set per tool, so you can **budget a chain before you run it** — read live prices from [getmindy.ai/mcp/tools](https://getmindy.ai/mcp/tools), never a transcribed number. → [credits.md](credits.md)

**3. Composable.** Search and lookup calls stand alone. A few tools save to your account on purpose, such as past performance and market watches. You pass the output of one as the input to the next — the *chain lives in your code or your agent*, not inside Mindy. This is what makes Mindy a building block instead of an app: you assemble the workflow.

## The boundary — what you build vs. what stays inside Mindy

The pipeline splits in two, and it's worth knowing which half you're calling. The **analysis** tools (`extract_compliance_matrix` → `scan_proposal_compliance` → `referee_proposal_compliance`) harvest requirements and check a draft. The first takes a `notice_id` or the solicitation text; the other two take those requirements plus your draft. The **drafting** tools (`draft_proposal`, `draft_proposal_section`) generate the narrative itself. Both are callable. An API key or a browser sign-in acts as your own account, so drafts can use the past performance saved in your Vault. If nothing is saved there, the draft stays general and the past-performance section is a form for you to fill in. Keep the key private.

---

**Next:** [Building on Mindy](building.md) — how to put these together from any platform · [Tool catalog](tools.md)
