---
name: find-contracts
description: Find U.S. federal contract work with Mindy. Use when the user says what they sell and wants government customers, asks what federal contracts, bids or opportunities are available, asks which contracts are ending soon or what an agency plans to buy, or asks where to start selling to the government.
---

# Find federal contract work

1. Call `find_opportunities` once, with the user's own words for what they sell. Add a place, agency or set-aside only if they named one. Do not ask about their company, codes or certifications first.
2. Show the result right away in three parts, following any presentation rules in the tool's response:
   - **Open now**: notices they can respond to today, nearest deadline first.
   - **Coming back**: contracts ending soon that may be bid again. These are not open solicitations.
   - **Coming soon**: purchases an agency has planned. Plans slip, and some are cancelled.
3. If one part is empty, say nothing matched there. If one part was unavailable, say it could not be checked. An empty "Open now" does not mean there is no market.
4. Leave out rows that only share a word with what the user sells.
5. Finish with one place to start, why, and one thing the result can't tell them. Then ask at most one plain question to narrow it down, and wait.

Later, if the user wants to go deeper on one result, call `understand_customer` with its notice id. For more of one part, page through `find_opportunities` instead of running a new search.

If the user asks to be alerted about new matches, confirm the search and how often before calling `schedule_market_search`, because it saves to their Mindy account.

## Rules for every answer

- Report only what a Mindy tool returned. If a tool failed or was unavailable, say it could not be checked. That is different from finding nothing, and neither one means zero.
- Say which facts come from the tool and which are your own reading of them.
- Copy names, dates, dollar amounts and contract numbers exactly, and keep the source links the tool gives.
- Use plain words. Explain any contracting term the user did not use first.
- If Mindy says the account is out of credits, tell the user and stop. Do not fill the gap from memory.
