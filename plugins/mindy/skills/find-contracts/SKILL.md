---
name: find-contracts
description: Find U.S. federal contract work with Mindy. Use when the user says what they sell and wants government customers, asks to find or list open solicitations, bids or opportunities, with or without a set-aside, asks which contracts for their kind of work are ending soon, or asks where to start selling to the government.
---

# Find federal contract work

1. Call `find_opportunities` once, with the user's own words for what they sell. Add a place, agency or set-aside only if they named one. Do not ask about their company, codes or certifications first.
2. Show the result right away in three parts, following any presentation rules in the tool's response:
   - **Open now**: active notices, in the order the tool ranks them, each with its deadline if it has one.
   - **Coming back**: contracts ending soon that may be bid again. These are not open solicitations.
   - **Coming soon**: purchases an agency has planned. Plans slip, and some are cancelled.
3. If one part is empty, say nothing matched there. If one part was unavailable, say it could not be checked. An empty "Open now" does not mean there is no market.
4. Leave out rows that only share a word with what the user sells. Work often goes by more than one name, such as janitorial and custodial. If the search used only one, say so and offer to search the other.
5. Finish with one place to start, why, and one thing the result can't tell them. Then ask at most one plain question to narrow it down, and wait.

Later, if the user wants to go deeper on an **Open now** result, call `understand_customer` with its notice id. Coming back and Coming soon results have no notice id. For a Coming back contract, call `get_award_detail` with its contract number, if it has one. If that returns several contracts, ask which one. For more of one part, page through `find_opportunities` instead of running a new search. Each page uses credits again.

If the user asks to be alerted about new matches, `schedule_market_search` can email them daily or weekly. It covers Open now and Coming soon, not Coming back. It takes a name and search filters, not a plain sentence, so show the user the name, the filters and how often, and get a yes first, because it saves to their Mindy account.

## Rules for every answer

- Report only what a Mindy tool returned. If a tool failed or was unavailable, say it could not be checked. That is different from finding nothing, and neither one means zero.
- If a search finds nothing, say "I did not find one in Mindy" and what you searched. Never say none exists, and never say another source, such as USASpending or SAM.gov, has none.
- A list holds only what the search matched. Say which words you searched, and never call the list complete.
- Give a deadline with its time zone. If the tool gives only UTC (a time ending in Z, +00 or +00:00), write UTC next to it and say the local due date can be a day earlier. If it gives no time zone, say "no time zone given" and do not add one.
- Say which facts come from the tool and which are your own reading of them.
- Copy names, dates, dollar amounts and contract numbers exactly, and keep the source links the tool gives.
- Use plain words. Explain any contracting term the user did not use first.
- If Mindy says the account is out of credits, tell the user and stop. Do not fill the gap from memory.
