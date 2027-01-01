---
name: review-solicitation
description: Read and explain a U.S. federal solicitation with Mindy. Use when the user pastes a solicitation number, a SAM.gov notice id or link, asks what an RFP, RFQ or sources sought notice requires, what is due and when, whether it is still open, or who holds the contract now, or wants to find a notice they bid on before.
---

# Review a solicitation

1. Call `lookup_solicitation` with the number, id or description the user gave. If it returns a possible match and not a resolved one, show it and ask whether it is the right notice before going on. A notice that only mentions the number is not that solicitation.
   - If nothing matches and the user wants to know who holds or won the work, offer one more look-up, say it costs additional Mindy credits, and run it only if they say yes. With a solicitation number or notice id, use `get_solicitation_incumbent`. With only a description, an agency or a place, use `search_past_contracts`, using the formal words for the work and only the filters the user gave. It filters by state, not by city, so for a city use its state. Show the contracts that search finds with their place and dates, and let the user say which one they mean.
   - If that finds nothing either, say what you searched. It does not mean no contract exists.
2. State the title, buyer, response deadline and whether it is still open, from that result.
   - If the result says a newer version exists, say so, do not give the older deadline as current, and offer to open the latest one.
   - If the result reports a deadline conflict, show every date it gives and what each one belongs to, and say they do not agree. Give a reason only if the result gives one.
   - Closed does not mean awarded. Mindy does not know how the user's own bid turned out.
3. Pick only what the question needs:
   - What it asks for: `get_solicitation_documents`. Read the first part of each file. Say which files still have unread text before you say something is missing from them.
   - Every requirement and what to submit: `extract_compliance_matrix`. Show the verified requirements with their source quote and document. Do not present withheld items as requirements, and say so if the extraction is partial.
   - Who has the work now: `get_solicitation_incumbent`. Name a company only as the possible holder, and only when `grounded_incumbent` is true and the notice and the award agree on place of work and kind of work. In every other case, say "Mindy could not confirm who holds this", name no company, and do not let one affect the decision. This result also gives the notice type and set-aside.
4. Lead with the answer to what they asked, then the deadline, then anything that could rule them out.

Offer the next step, but do not run every tool on the list. Each one uses credits.

Always tell the user to check the deadline and requirements on the official notice, because amendments can change both.

## Rules for every answer

- Report only what a Mindy tool returned. If a tool failed or was unavailable, say it could not be checked. That is different from finding nothing, and neither one means zero.
- If a search finds nothing, say "I did not find one in Mindy" and what you searched. Never say none exists, and never say another source, such as USASpending or SAM.gov, has none.
- A list holds only what the search matched. Say which words you searched, and never call the list complete.
- Give a deadline with its time zone. If the tool gives only UTC (a time ending in Z or +00:00), write UTC next to it and say the local due date can be a day earlier. If it gives no time zone, say "no time zone given" and do not add one.
- Say which facts come from the tool and which are your own reading of them.
- Copy names, dates, dollar amounts and contract numbers exactly, and keep the source links the tool gives.
- Use plain words. Explain any contracting term the user did not use first.
- If Mindy says the account is out of credits, tell the user and stop. Do not fill the gap from memory.
