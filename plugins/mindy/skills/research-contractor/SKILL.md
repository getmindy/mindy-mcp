---
name: research-contractor
description: Research a U.S. federal contractor with Mindy. Use when the user asks about a company's government contracts, federal customers, award history or SAM.gov registration, wants to size up a competitor, or is looking for teaming partners or subcontractors.
---

# Research a contractor

1. For one named company, call `get_contractor_profile`. If it returns several matches, show them and ask which one. Do not pick for the user. Do the same if `get_contractor_award_history` or `lookup_sam_entity` returns several.
2. Add only what the question needs:
   - A longer award history: `get_contractor_award_history`, using the company's UEI (its SAM.gov id) once you have it
   - Registration and certifications: `lookup_sam_entity`
   - One contract in detail: `get_award_detail`, using the contract number. If it returns several, ask which one.
3. For "who does this kind of work" or teaming partners, call `find_capable_contractors`. It needs an industry code (NAICS) or a product or service code (PSC). Never guess one. If the user has not given one, call `get_keyword_coverage` with what they do, show the leading codes, and let them choose. If it answered from related search terms because their own words matched nothing, say so.
   For "who has this contract" when the user gives only a description, call `search_past_contracts` with the formal words for the work and the agency or place they named. The search filters by state, not by city: for a city, use its state. These are possible matches. Show where the work was done, the dates, and whether each contract has ended, and let the user say which one they mean. If the result says the search was widened, say that too. The right contract may not be in the list.
   For the biggest firms, call `search_contractors` with a NAICS code or a state. Its keyword matches company names, not kinds of work.
4. No match means the company is not in the award data Mindy searched. It does not prove the company has never had federal work. It may have been a subcontractor, or be listed under another name.
5. Say what a dollar total covers, using the tool's own description of it when it gives one. If it doesn't, say the period and scope were not stated. A company profile can include its parent and sister companies, while an award history covers one registration, so do not compare the two totals.

## Rules for every answer

- Report only what a Mindy tool returned. If a tool failed or was unavailable, say it could not be checked. That is different from finding nothing, and neither one means zero.
- If a search finds nothing, say "I did not find one in Mindy" and what you searched. Never say none exists, and never say another source, such as USASpending or SAM.gov, has none.
- A list holds only what the search matched. Say which words you searched, and never call the list complete.
- Give a deadline with its time zone. If the tool gives only UTC (a time ending in Z, +00 or +00:00), write UTC next to it and say the local due date can be a day earlier. If it gives no time zone, say "no time zone given" and do not add one.
- Say which facts come from the tool and which are your own reading of them.
- Copy names, dates, dollar amounts and contract numbers exactly, and keep the source links the tool gives.
- Use plain words. Explain any contracting term the user did not use first.
- If Mindy says the account is out of credits, tell the user and stop. Do not fill the gap from memory.
