# Accman.ai skill, v0.5.0

An AI Account Manager for B2B SaaS and recurring-revenue teams. Give it customer data and it returns a detailed, evidence-backed review: who is at risk, why, what it is worth, and what to do first.

## Try it

- "Review my customers for churn risk" with your CSV files
- "Show me a demo with the sample data"
- "Prepare me for my call with Harbour Freightways"
- "What changed since last week's review?"
- "Backtest this on the customers we lost"

Needs Python 3.9 or later where the skill runs. No other packages. The script works on local files and makes no network calls.

## What it does not do

It does not connect to your CRM or email by itself, send messages, or remember customers between chats. Its limits are starting points and have not been validated on real churn. Run the backtest on your own history before relying on it.

## Changes in 0.5.0

- Reads every free-text note, of any age. Before, only the last eight per customer were shown, cut at 300 characters
- Word matches about leaving are now prompts to read, and must be confirmed or dismissed
- Fixed: a fall of exactly 20% was missed
- The backtest accepts a review file, and uses each note only from its own date
- Withholds passwords, keys and card numbers found in an export, and says where they are
- Shows the last day to give notice, and sorts renewals by the first deadline
- Compares with an earlier export directly, including ARR, seats, users, owners and deleted notes
- Counts part payments, and the backtest starts from the day notice was given
- Says when a customer has no recent usage figure, and marks an unread report as a draft
- Lighter path for small files
- New limit `invoice_days`, and shared problems are grouped by issue key with the ARR involved
- New guidance on private details, partner requests, approvals, file names and the user's own rules

## Changes in 0.4.0

- Instructions rewritten: clearer triggers, reasons behind each rule, answers sized to the question
- Tested by AI agents that had not seen the skill, on three realistic tasks
- Fixed: login and ticket columns in a CRM export were ignored when other files were present
- Logins are no longer reported as active users
- New: `--customer NAME` prints everything on file for one customer, so a call brief takes one step
- New in the review file: `_order` for the order of actions, `expansion` for customers who said they want more
- Asking about notice periods, termination clauses or a full data export now counts as a warning to check
- New report sections: the same problem at more than one customer, and accounts without enough data to judge

## Changes in 0.3.0

- Works in any AI tool that supports Agent Skills, including Claude, Codex, Gemini CLI, Cursor and GitHub Copilot
- Neutral wording, a compatibility note, and help for Windows

## Changes in 0.2.0

- Script for all totals, dates, signals and labels
- Exact rules for each label, and a check of how firm each one is
- Protection against text planted in customer data
- Data checks: duplicates, conflicts, unclear dates, missing values, old exports
- Detailed report in Markdown and HTML
- Comparison with an earlier review, and a backtest on customers who left
- Two-way contact, feedback, MRR and licence fields added to the schema
- Playbooks, blank templates, and a sample dataset that matches the schema
