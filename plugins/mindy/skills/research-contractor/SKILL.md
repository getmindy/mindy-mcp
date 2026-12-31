---
name: research-contractor
description: Research a U.S. federal contractor with Mindy. Use when the user asks about a company's government contracts, federal customers, award history or SAM.gov registration, wants to size up a competitor, or is looking for teaming partners or subcontractors.
---

# Research a contractor

1. For one named company, call `get_contractor_profile`. If it returns several matches, show them and ask which one. Do not pick for the user.
2. Add only what the question needs:
   - A longer award history: `get_contractor_award_history`, using the company's UEI (its SAM.gov id) once you have it
   - Registration and certifications: `lookup_sam_entity`
   - One contract in detail: `get_award_detail`, using the contract number
3. For "who does this kind of work" or teaming partners, call `find_capable_contractors`. For the biggest firms in a market, call `search_contractors`.
4. No match means the company is not in the award data Mindy searched. It does not prove the company has never had federal work. It may have been a subcontractor, or be listed under another name.
5. Say what a dollar figure covers. Totals are usually money committed so far on prime contracts, not revenue and not the contract's maximum value.

Link to the company's Mindy page when the tool gives one.

## Rules for every answer

- Report only what a Mindy tool returned. If a tool failed or was unavailable, say it could not be checked. That is different from finding nothing, and neither one means zero.
- Say which facts come from the tool and which are your own reading of them.
- Copy names, dates, dollar amounts and contract numbers exactly, and keep the source links the tool gives.
- Use plain words. Explain any contracting term the user did not use first.
- If Mindy says the account is out of credits, tell the user and stop. Do not fill the gap from memory.
