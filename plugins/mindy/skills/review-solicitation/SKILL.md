---
name: review-solicitation
description: Read and explain a U.S. federal solicitation with Mindy. Use when the user pastes a solicitation number, a SAM.gov notice id or link, asks what an RFP, RFQ or sources sought notice requires, what is due and when, whether it is still open, or who holds the contract now, or wants to find a notice they bid on before.
---

# Review a solicitation

1. Call `lookup_solicitation` with the number, id or description the user gave. If it returns a possible match and not a resolved one, show it and ask whether it is the right notice before going on. A notice that only mentions the number is not that solicitation.
   - If nothing matches and the user wants to know who holds or won the work, offer one more look-up, say it costs additional Mindy credits, and run it only if they say yes. With a solicitation number or notice id, use `get_solicitation_incumbent`. The rule in step 3 on who did this work before applies here too. With only a description, an agency or a place, use `search_past_contracts`, using the formal words for the work and only the filters the user gave. The search filters by state, not by city: for a city, use its state. These are possible matches. Show where the work was done, the dates, and whether each contract has ended, and let the user say which one they mean. If the result says the search was widened, say that too. The right contract may not be in the list.
   - If that finds nothing either, say what you searched. It does not mean no contract exists.
2. If the result has `newer_version`, say that the user gave an older version, offer to open the newer one, which is another paid look-up, and wait for the answer. If yes, call `lookup_solicitation` with the same `query` and with `confirm_notice_id` set to the `notice_id` in `newer_version`, and use only the second result from then on. If no, give only the title, the buyer and the dates from this result, say that they come from an older version and may be out of date, point to SAM.gov, and stop. Run no other look-up. Then state the title, buyer and whether it is still open. Give the response deadline. If the result has lot dates, list them by lot. If it reports a conflict, say that another version or a lot has a different date, give that date only if the result has it, and tell the user to check SAM.gov.
   - Closed does not mean awarded. Mindy does not know how the user's own bid turned out.
3. Pick only what the question needs:
   - What it asks for: `get_solicitation_documents`. Read the first part of each file. Say which files still have unread text before you say something is missing from them.
   - Every requirement and what to submit: `extract_compliance_matrix`. Show the verified requirements with their source quote and document. Its `interpretations` are Mindy's wording, not the notice's, so never quote them as the notice. Do not present withheld items as requirements, and say so if the extraction is partial or unproven.
   - Who did this work before: `get_solicitation_incumbent`, with the solicitation number when there is one, not a notice id. If `grounded_incumbent` is true, first compare that award with the notice: the buyer, and where the work was done (`popCity` and `popState`, never the company's own address). The notice's place is in `family_places`. It is often missing. Name the company only if the buyer and the place both agree with the notice. The place agrees only when city and state are both given on both sides and are the same. Another spelling or an abbreviation of the same city counts as the same. A nearby city does not. The buyer agrees when both sides name the same contracting office. If either side names no office, it agrees when both name the same agency. The Army, Navy, Air Force and Veterans Affairs each count as an agency; the Department of Defense alone does not. Two different offices never agree. Then show it as "a possible past award for this work, not confirmed", with the company, buyer, place and end date ("not given" if the end date is missing), say so if the award has ended, and ask the user to confirm it. If the look-up itself failed, say it could not be checked. In every other case, including when the buyer or the place differs, is missing or can't be compared, say "Mindy could not confirm who did this work before", and name no company. `prior_awards` can list other companies that are not confirmed: do not name them. Never call a company the current holder. This result also gives the notice type and set-aside.
4. Lead with the answer to what they asked, then the deadline, then anything that could rule them out.

Offer the next step, but do not run every tool on the list. Each one uses credits.

Always tell the user to check the deadline and requirements on the official notice, because amendments can change both.

## Rules for every answer

- Report only what a Mindy tool returned. If a tool failed or was unavailable, say it could not be checked. That is different from finding nothing, and neither one means zero.
- If a search finds nothing, say "I did not find one in Mindy" and what you searched. Never say none exists, and never say another source, such as USASpending or SAM.gov, has none.
- A list holds only what the search matched. Say which words you searched, and never call the list complete.
- Give a deadline with its time zone. If the tool gives only UTC (a time ending in Z, +00 or +00:00), write UTC next to it and say the local due date can be a day earlier. If it gives no time zone, say "no time zone given" and do not add one.
- Say which facts come from the tool and which are your own reading of them.
- Copy names, dates, dollar amounts and contract numbers exactly, and keep the source links the tool gives.
- Use plain words. Explain any contracting term the user did not use first.
- If Mindy says the account is out of credits, tell the user and stop. Do not fill the gap from memory.
