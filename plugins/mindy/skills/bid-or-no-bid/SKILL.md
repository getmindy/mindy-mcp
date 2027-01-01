---
name: bid-or-no-bid
description: Decide whether to bid on a U.S. federal solicitation with Mindy. Use when the user asks should I bid, is this worth pursuing, can I win this, go or no-go, or asks for a bid decision on a contract opportunity.
---

# Decide whether to bid

1. If the user named a solicitation, call `lookup_solicitation` and confirm it is the right one and still open. If a newer version exists, use that one's deadline. If the result reports a deadline conflict, show every date it gives and what each one belongs to, and say they do not agree. Give a reason only if the result gives one. If the deadline has passed, say so and stop.
2. Call `evaluate_bid_decision` with no inputs to get the current checks and scoring factors.
3. Go through the must-pass checks first. Answer the ones the notice settles. Ask the user about the ones only they know, such as licenses, bonding and past work, in one short message. Never assume a yes. The tool does not flag a check left unanswered, so list any that are still open and do not give a score until they are settled.
4. If a must-pass check fails, that is a no-bid. Say which one and stop, unless the user wants to look at teaming with another company.
5. If they all pass, gather only the facts that would change the decision:
   - Possible current holder: `get_solicitation_incumbent`. Name a company only as the possible holder, and only when `grounded_incumbent` is true and the notice and the award agree on place of work and kind of work. In every other case, say "Mindy could not confirm who holds this", name no company, and do not let one affect the decision.
   - How many small businesses can do the work: `assess_market_depth`, with the industry code (`naics`) from the lookup result. If the lookup gave no code, skip this and say it was not checked. Use `capable_depth`, not `market_depth`: the second one also counts firms with no proven work. Say "of the companies Mindy checked", because it can be a sample.
   - Requirements: `extract_compliance_matrix`
6. Agree the factor ratings with the user, then call `evaluate_bid_decision` again with the answers and ratings. Leave out any factor nobody can rate.
7. Give the recommendation, the score and how many of the ten factors it is based on, the two or three facts behind it, and what is still unknown. An unknown stays unknown. Do not score it as if it were good or bad news.

`build_pursuit_dossier` puts the notice, possible current holder (the same rule applies), market, labor rates and contacts in one report. It does not include a requirements list, and it is one of Mindy's most expensive tools. Call `get_balance`, tell the user what they have, and run it only if they say yes.

The decision is the user's. A score is a way to think it through, not a prediction that they will win.

## Rules for every answer

- Report only what a Mindy tool returned. If a tool failed or was unavailable, say it could not be checked. That is different from finding nothing, and neither one means zero.
- If a search finds nothing, say "I did not find one in Mindy" and what you searched. Never say none exists, and never say another source, such as USASpending or SAM.gov, has none.
- A list holds only what the search matched. Say which words you searched, and never call the list complete.
- Give a deadline with its time zone. If the tool gives only UTC (a time ending in Z or +00:00), write UTC next to it and say the local due date can be a day earlier. If it gives no time zone, say "no time zone given" and do not add one.
- Say which facts come from the tool and which are your own reading of them.
- Copy names, dates, dollar amounts and contract numbers exactly, and keep the source links the tool gives.
- Use plain words. Explain any contracting term the user did not use first.
- If Mindy says the account is out of credits, tell the user and stop. Do not fill the gap from memory.
