# Signals, limits and labels

The script applies these. They are starting points, not limits proven on real churn.

## Signals

| Kind | Signal | Limit | Serious |
|---|---|---|---|
| Usage | `usage-drop` | 20% below the average of the last three periods | |
| Usage | `usage-decline` | 30% below a year ago, or below the first of five or more months | |
| Engagement | `champion-left` | Departed, and no other champion on file | Yes |
| Engagement | `buyer-quiet` | No two-way contact with the decision-maker for over 45 days | |
| Engagement | `missed-contact` | A no-show or unanswered message in the last 45 days | |
| Support | `ticket-open` | High priority, open over 7 days | |
| Support | `ticket-urgent` | Urgent, open over 7 days | Yes |
| Support | `ticket-repeat` | The same problem three times in 120 days | |
| Commercial | `overdue` | Any unpaid invoice past its due date (`invoice_days` allows a grace period) | |
| Commercial | `leaving-talk` | Words about other vendors, switching, cancelling, notice periods, termination clauses or a full data export. A word match only, so confirm by reading | Yes |
| Commitments | `late-commitment` | Something we promised is past due | |
| Sentiment | `low-feedback` | 6 of 10 or lower, or negative, in the last 90 days | |

**Not signals on their own:** a close renewal date, a usage dip that repeats last year's, an outbound email, low-priority tickets.

## Labels, checked in this order

1. **Insufficient data:** no usage and no two-way contact in the last 90 days, no serious issue and fewer than two kinds of signal.
2. **Critical:** three or more kinds of signal, with renewal within 60 days or already passed.
3. **At risk:** two or more kinds of signal, or one serious issue.
4. **Needs attention:** one kind of signal, or the contract date has passed.
5. **Healthy:** nothing adverse in the data supplied. Not a promise of renewal.

Several signals of one kind count once. Three usage measures falling together is one problem seen three ways.

## Firmness

The rules are re-applied 27 times with stricter and looser limits. "Firm" means the label never changed. "Borderline" means a small difference would change it, so say so when discussing that account.

## Confidence

Counts how many of six kinds of data are available: usage, contact, stakeholders, support, billing, feedback. Five or more is good, three or four moderate, fewer limited. It describes the data, not the accuracy of the label.

## Reading beyond the rules

Consider before finalising:
- **Benign causes:** holidays, term dates, migrations, reorganisations, a seat clean-up.
- **Good news that hides risk:** growing use while they compare vendors.
- **Soft bad news:** "reviewing all our tools", "new CFO", "let's pick this up next quarter".
- **Quiet leaving:** back on the old system, running another product alongside, asking what ending involves, staff preferring something else.
- **False leaving:** another contract, an idea they dropped, a story from before they were your customer.
- **Fixability:** a missed promise can be repaired this week. A shutdown cannot.

Record what you decide in `review.json`, so the label, totals and report stay consistent.

## Changing the limits

Save the ones to change in a JSON file and pass `--config rules.json`:

```json
{"drop_recent": 0.25, "quiet_days": 60, "ticket_days": 5, "critical_days": 90}
```

Available: drop_recent, drop_year, quiet_days, missed_days, ticket_days, invoice_days, critical_days, stale_days, seat_full, growth_year, text_days, repeat_count, repeat_days, low_feedback.
