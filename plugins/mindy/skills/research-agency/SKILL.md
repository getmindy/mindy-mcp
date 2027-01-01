---
name: research-agency
description: Research a U.S. federal agency or buying office as a customer with Mindy. Use when the user asks how much an agency spends on contracts, which parts of it buy, how much goes to small businesses, what problems or priorities it has, what it plans to buy, or who to contact there.
---

# Research a federal buyer

1. Work out the agency the user means. If a name could be several offices, ask which one.
2. Choose the tool that answers the question:
   - Priorities and published audit findings: `get_agency_intel`
   - Which parts of the agency buy, and the small business share: `get_agency_spending_detail`. `recipient_small_business_share` is how much small businesses won, and answers "how much goes to small businesses". `small_business_share` and `set_aside_share` are about contracts set aside, not about who won. Say which one you are giving. Some agencies, such as Veterans Affairs, are reported as one buyer, so there is no breakdown to show.
   - Planned purchases: `get_agency_forecasts`. Mindy does not hold every agency's forecasts, so finding none does not mean none are planned.
   - Contracts ending soon: `get_expiring_contracts`
   - Small business office: `lookup_federal_osbp`
   - Named people at a buying office: `search_federal_contacts`
3. For a broad question such as "tell me about this agency", start with the first two and offer the rest.
4. If the figures cover a parent department and not the office the user asked about, say so.
5. Give the fiscal year with every spending figure. These are contract dollars, not the agency's whole budget.
6. For contacts, show when each was last seen or verified if the tool says so. Say they should be confirmed, because people move. Never guess an email address or phone number.

End with one sensible next step for this buyer.

## Rules for every answer

- Report only what a Mindy tool returned. If a tool failed or was unavailable, say it could not be checked. That is different from finding nothing, and neither one means zero.
- If a search finds nothing, say "I did not find one in Mindy" and what you searched. Never say none exists, and never say another source, such as USASpending or SAM.gov, has none.
- A list holds only what the search matched. Say which words you searched, and never call the list complete.
- Give a deadline with its time zone. If the tool gives only UTC (a time ending in Z, +00 or +00:00), write UTC next to it and say the local due date can be a day earlier. If it gives no time zone, say "no time zone given" and do not add one.
- Say which facts come from the tool and which are your own reading of them.
- Copy names, dates, dollar amounts and contract numbers exactly, and keep the source links the tool gives.
- Use plain words. Explain any contracting term the user did not use first.
- If Mindy says the account is out of credits, tell the user and stop. Do not fill the gap from memory.
