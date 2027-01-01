---
name: bid-or-no-bid
description: Decide whether to bid on a U.S. federal solicitation with Mindy. Use when the user asks should I bid, is this worth pursuing, can I win this, go or no-go, or asks for a bid decision on a contract opportunity.
---

# Decide whether to bid

1. If the user named a solicitation, call `lookup_solicitation` and confirm it is the right one. If the result has `newer_version`, say that the user gave an older version, offer to open the newer one, which is another paid look-up, and wait for the answer. If yes, call `lookup_solicitation` with the same `query` and with `confirm_notice_id` set to the `notice_id` in `newer_version`, and use only the second result from then on. If no, give only the title, the buyer and the dates from this result, say that they come from an older version and may be out of date, point to SAM.gov, and stop. Run no other look-up. Confirm it is still open. Give the response deadline. If the result has lot dates, list them by lot. If it reports a conflict, say that another version or a lot has a different date, give that date only if the result has it, and tell the user to check SAM.gov. If every date given has passed, say so and stop.
2. Call `evaluate_bid_decision` with no inputs to get the current checks and scoring factors.
3. Go through the must-pass checks first. Answer the ones the notice settles. Ask the user about the ones only they know, such as licenses, bonding and past work, in one short message. Never assume a yes. The tool does not flag a check left unanswered, so list any that are still open and do not give a score until they are settled.
4. If a must-pass check fails, that is a no-bid. Say which one and stop, unless the user wants to look at teaming with another company.
5. If they all pass, gather only the facts that would change the decision. Before you run these look-ups, say which ones you will run and that each uses Mindy credits, point to the prices at getmindy.ai/mcp/tools, and ask once for all of them:
   - Who did this work before: `get_solicitation_incumbent`, with the solicitation number when there is one, not a notice id. If `grounded_incumbent` is true, first compare that award with the notice: the buyer, and where the work was done (`popCity` and `popState`, never the company's own address). The notice's place is in `family_places`. It is often missing. Name the company only if the buyer and the place both agree with the notice. The place agrees only when city and state are both given on both sides and are the same. Another spelling or an abbreviation of the same city counts as the same. A nearby city does not. The buyer agrees when both sides name the same contracting office. If either side names no office, it agrees when both name the same agency. The Army, Navy, Air Force and Veterans Affairs each count as an agency; the Department of Defense alone does not. Two different offices never agree. Then show it as "a possible past award for this work, not confirmed", with the company, buyer, place and end date ("not given" if the end date is missing), say so if the award has ended, and ask the user to confirm it. If the look-up itself failed, say it could not be checked. In every other case, including when the buyer or the place differs, is missing or can't be compared, say "Mindy could not confirm who did this work before", and name no company. `prior_awards` can list other companies that are not confirmed: do not name them. Never call a company the current holder. Until the user confirms it, do not count it for or against bidding.
   - How many small businesses can do the work: `assess_market_depth`, with the industry code (`naics`) from the lookup result. If the lookup gave no code, skip this and say it was not checked. Use `capable_depth`, not `market_depth`: the second one also counts firms with no proven work. Say "of the companies Mindy checked", because it can be a sample.
   - Requirements: `extract_compliance_matrix`. Show the verified requirements with their source quote and document. Its `interpretations` are Mindy's wording, not the notice's, so never quote them as the notice. Do not present withheld items as requirements, and say so if the extraction is partial or unproven.
6. Agree the factor ratings with the user, then call `evaluate_bid_decision` again with the answers and ratings. Leave out any factor nobody can rate.
7. Give the recommendation, the score and how many of the ten factors it is based on, the two or three facts behind it, and what is still unknown. An unknown stays unknown. Do not score it as if it were good or bad news.

`build_pursuit_dossier` puts the notice, a possible past award and that company's finances, market, labor rates and contacts in one report. The same rule applies: unless the buyer and the place both agree with the notice, leave out that company's finances and contacts, and do not name it anywhere in the report. It does not include a requirements list, and it is one of Mindy's most expensive tools. Call `get_balance`, tell the user what they have, and run it only if they say yes.

The decision is the user's. A score is a way to think it through, not a prediction that they will win.

## Rules for every answer

- Report only what a Mindy tool returned. If a tool failed or was unavailable, say it could not be checked. That is different from finding nothing, and neither one means zero.
- If a search finds nothing, say "I did not find one in Mindy" and what you searched. Never say none exists, and never say another source, such as USASpending or SAM.gov, has none.
- A list holds only what the search matched. Say which words you searched, and never call the list complete.
- Give a deadline with its time zone. If the tool gives only UTC (a time ending in Z, +00 or +00:00), write UTC next to it and say the local due date can be a day earlier. If it gives no time zone, say "no time zone given" and do not add one.
- Say which facts come from the tool and which are your own reading of them.
- Copy names, dates, dollar amounts and contract numbers exactly, and keep the source links the tool gives.
- Use plain words. Explain any contracting term the user did not use first.
- If Mindy says the account is out of credits, tell the user and stop. Do not fill the gap from memory.
