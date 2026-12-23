# The report

The script builds these sections in this order. Sections with nothing to show say so, or are left out.

1. **Summary:** your `_summary`, or an automatic one, then accounts by status
2. **Security notice:** records containing text that tries to direct an AI
3. **Revenue:** by currency, with flagged, renewing and duplicate amounts
4. **What to do first:** up to ten accounts with owner and next action
5. **Same problem at more than one customer:** open tickets that share an issue key or similar wording, with the ARR they touch
6. **Every account:** status, main reason, ARR, renewal, confidence, firmness
7. **What changed since the last review:** with `--previous`
8. **Account details:** facts with record IDs, interpretation, other explanations, recommendation, gaps
9. **Not enough data to judge:** what is known and how to find out
10. **Looked worrying, but explained:** seasonal dips and signals set aside, with reasons
11. **Renewals in the next 90 days**
12. **Possible expansion**
13. **What past actions led to:** when outcomes are recorded
14. **Data checks:** duplicates, conflicts, missing values, unclear dates
15. **How labels were decided:** every limit used

## Writing your parts

- Lead with the point. "TechCorp may be drifting: usage and contact fell in the same month."
- Be specific. "Ask Priya on Thursday whether the plant migration paused their reports" beats "engage the customer".
- Give the harmless explanation a fair hearing, with a way to check it.
- Use "may" or "suggests" once, where the doubt is. Do not hedge every sentence.
- Never write "will churn", "guaranteed" or a percentage chance.
- Do not repeat figures that the tables already show.
