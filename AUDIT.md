# How Mindy's tools are checked

This page describes how tool output is reviewed. It is a description of the process, not a guarantee that every answer is right. Check anything you will base a bid, a contact or a teaming call on against its source.

## The question

Each check asks: *would this mislead someone who didn't double-check it?* Findings are rated by impact:

- **S1, decision-changing:** a wrong output could change a bid, a contact, or a teaming call. Fixed first.
- **S2:** would be caught on review.
- **S3:** cosmetic.

## The steps

1. **Compare with the source.** Output is compared to where the data comes from: SEC EDGAR (financials), USASpending and SAM.gov (awards, opportunities, contacts), GSA CALC (pricing).
2. **Fix it in the shared code.** A finding is fixed in the shared library, so the API, app and map get the same fix.

## If you're building on Mindy

Read `_meta.grounded` on each response ([docs/grounding.md](docs/grounding.md)). `false` means the result is not confirmed: it can mean nothing was found, a lookup timed out, or a result is not corroborated.

Found a wrong answer? Open an issue or email `support@getmindy.ai`.
