---
name: review-solicitation
description: Read and explain a U.S. federal solicitation with Mindy. Use when the user pastes a solicitation number, a SAM.gov notice id or link, asks what an RFP, RFQ or sources sought notice requires, what is due and when, who holds the contract now, or what happened to a past bid.
---

# Review a solicitation

1. Call `lookup_solicitation` with the number, id or description the user gave. If it returns a possible match and not a resolved one, show it and ask whether it is the right notice before going on.
2. State the title, buyer, notice type, response deadline with its time zone, set-aside, and whether it is still open. A closed notice is not the same as an awarded contract.
3. Pick only what the question needs:
   - What it asks for: `get_solicitation_documents`. Read the first part of each file. Say which files still have unread text before you say something is missing from them.
   - Every requirement and what to submit: `extract_compliance_matrix`. Show the verified requirements with their source quote and document. Do not present withheld items as requirements, and say so if the extraction is partial.
   - Who has the work now: `get_solicitation_incumbent`. Call it the likely current holder and give the reason for the match. If there is no clear match, say so.
4. Lead with the answer to what they asked, then the deadline, then anything that could rule them out.

Offer the next step, but do not run every tool on the list. Each one uses credits.

Always tell the user to check the deadline and requirements on the official notice, because amendments can change both.

## Rules for every answer

- Report only what a Mindy tool returned. If a tool failed or was unavailable, say it could not be checked. That is different from finding nothing, and neither one means zero.
- Say which facts come from the tool and which are your own reading of them.
- Copy names, dates, dollar amounts and contract numbers exactly, and keep the source links the tool gives.
- Use plain words. Explain any contracting term the user did not use first.
- If Mindy says the account is out of credits, tell the user and stop. Do not fill the gap from memory.
