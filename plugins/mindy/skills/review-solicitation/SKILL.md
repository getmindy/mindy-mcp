---
name: review-solicitation
description: Read and explain a U.S. federal solicitation with Mindy. Use when the user pastes a solicitation number, a SAM.gov notice id or link, asks what an RFP, RFQ or sources sought notice requires, what is due and when, whether it is still open, or who holds the contract now, or wants to find a notice they bid on before.
---

# Review a solicitation

1. Call `lookup_solicitation` with the number, id or description the user gave. If it returns a possible match and not a resolved one, show it and ask whether it is the right notice before going on. A notice that only mentions the number is not that solicitation.
   - If nothing matches and the user wants to know who holds or won the work, do not stop there. With a solicitation number or notice id, try `get_solicitation_incumbent`. With only a description, an agency or a place, try `search_past_contracts`, using the formal words for the work and only the filters the user gave. A contract it finds is a possible match: give the evidence and let the user confirm.
   - If those find nothing either, say what you searched. It does not mean no contract exists.
2. State the title, buyer, response deadline and whether it is still open, from that result.
   - If the result says a newer version exists, say so, do not give the older deadline as current, and offer to open the latest one.
   - If it reports a deadline conflict, say so and show the dates it gives.
   - Closed does not mean awarded. Mindy does not know how the user's own bid turned out.
3. Pick only what the question needs:
   - What it asks for: `get_solicitation_documents`. Read the first part of each file. Say which files still have unread text before you say something is missing from them.
   - Every requirement and what to submit: `extract_compliance_matrix`. Show the verified requirements with their source quote and document. Do not present withheld items as requirements, and say so if the extraction is partial.
   - Who has the work now: `get_solicitation_incumbent`. Mindy matches past awards by words and product codes and does not rule out an award from another place, so even a "high" confidence match can be the wrong contract. Before you name a company, compare the award with the notice: place of work, kind of work, buying office and end date, where the result gives them.
     - If any conflicts, such as another city or a contract that ended years ago, say the current holder was not found. Mention that award only as a mismatch.
     - If the place or the kind of work is missing on either side, say it could not be checked, and do not call that company the holder.
     - If place and kind of work agree and nothing else conflicts, call it a possible current holder. Give the award number and the evidence, and tell the user to confirm with the contracting office.
     - This result also gives the notice type and set-aside.
4. Lead with the answer to what they asked, then the deadline, then anything that could rule them out.

Offer the next step, but do not run every tool on the list. Each one uses credits.

Always tell the user to check the deadline and requirements on the official notice, because amendments can change both.

## Rules for every answer

- Report only what a Mindy tool returned. If a tool failed or was unavailable, say it could not be checked. That is different from finding nothing, and neither one means zero.
- If a search finds nothing, say "I did not find one in Mindy" and what you searched. Never say none exists, and never say another source, such as USASpending or SAM.gov, has none.
- A list holds only what the search matched. Say which words you searched, and never call the list complete.
- Give a deadline with its time zone. If the tool gives only UTC (a time ending in Z or +00:00), write UTC next to it and say the local due date can be a day earlier.
- Say which facts come from the tool and which are your own reading of them.
- Copy names, dates, dollar amounts and contract numbers exactly, and keep the source links the tool gives.
- Use plain words. Explain any contracting term the user did not use first.
- If Mindy says the account is out of credits, tell the user and stop. Do not fill the gap from memory.
