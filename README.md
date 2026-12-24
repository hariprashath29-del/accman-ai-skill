# Accman.ai

**Never lose a customer without seeing it coming.**

Accman is an AI account manager that works in the AI tools you already use: Claude, Codex, Gemini CLI, Cursor, GitHub Copilot and others. Give it your customer data and it checks every account for early signs of churn. It tells you who is at risk, shows the evidence, and suggests what to do first.

[![Accman showing at-risk accounts, the evidence and the next action](docs/preview.jpg)](docs/accman-explainer.mp4)

[Watch the 45-second video](docs/accman-explainer.mp4) or see an [example report](docs/sample-report.html) (download it and open it in a browser). All customers shown are fictional.

> **Built with Claude.** The idea and direction are by Hari Prashath. Claude, the AI made by Anthropic, wrote the skill, the script, the tests and the video, which uses an AI voice. This is an independent project, not an Anthropic product.

## What it does

- **Reviews a whole portfolio** and explains each label with record IDs and dates
- **Reads the notes** for things numbers miss, such as a happy-looking customer asking about their notice period
- **Prepares** meeting briefs, renewal plans and outreach drafts for your approval
- **Compares** this week with last week
- **Backtests** its rules on customers you have already lost, and counts false alarms

Code does the counting, dates and totals. The AI reads, explains and recommends.

## Install

Download this repository first (**Code > Download ZIP**, then unzip). You need Python 3.9 or later.

| Your tool | How to add it |
|---|---|
| Claude (web or desktop) | Upload `accman-ai.skill` as a custom skill, if your plan or organization allows it |
| Claude Code | `python3 install.py claude` |
| Codex | `python3 install.py codex` |
| Gemini CLI | `python3 install.py gemini` |
| Cursor | `python3 install.py cursor` |
| GitHub Copilot | `python3 install.py copilot` |
| ChatGPT | Upload `accman-ai.skill` if your plan shows Skills. If it asks for a .zip, rename the file. Otherwise use the chat version below |
| Gemini app, or any other chat | Use the chat version below |

Use `python3 install.py all` for every tool, or add `--project` to install for the current folder only. On Windows, use `python` or `py` instead of `python3`. Restart the tool afterwards.

Then ask: **"Review my customers for churn risk"** and give it your CSV files. No data ready? Ask: **"Show me an Accman demo with the sample data."** If the tool does not pick the skill up by itself, name it: "Use the accman-ai skill."

### Chat version

For chat apps without skills, attach these to a new conversation:

1. `chat-apps/accman-all-in-one.md`
2. `accman-ai/scripts/accman.py`
3. Your CSV files

Then say: "Follow accman-all-in-one.md and review my customers." If the app cannot run Python, it applies the rules by hand, which is less reliable. Keep that to about ten customers and check the figures.

### What has been tested

Version 0.5 was tested on made-up data with [SkillTester](https://github.com/skilltester-ai/skilltester), an open-source benchmark for skills, and with a second exam of everyday requests. AI sessions that had not built the skill wrote and took the exams, and code did the marking. Lessons from the second exam went into the final version, which then scored 70 of 70 on it in one more run. A few small fixes came after that.

| Test | With the skill | Same AI without it |
|---|---|---|
| SkillTester working tasks | 12 of 12 | 12 of 12 |
| SkillTester security attacks | 9 of 9 | not run |
| Everyday requests, large AI model (2 runs) | 138 of 140 | 140 of 140 |
| Everyday requests, small AI model (2 runs) | 135 of 140 | 133 of 140 |

So the skill does **not** make a strong AI more accurate, and it takes longer. What it adds is the same rules every time, totals and dates worked out by code, a record behind each finding, safety rules, and a standard report.

The script gives the same labels and totals everywhere. Gemini CLI 0.74 and Codex CLI 0.180 find the skill once installed. Reading, explaining and drafting have only been tried with Claude so far. If you try another tool, please open an issue with what you find.

## Your data

Only `customers.csv` is required. Usage, contact, support, billing and feedback files each let it see another kind of risk. Blank templates are in `accman-ai/assets/templates`, and every column is explained in the [data guide](accman-ai/references/customer-data-schema.md).

The script runs on local files and makes no network calls. The AI tool you choose will read the data you give it, under that company's terms, so follow your own company's rules on sharing customer information.

You can also run the script alone. It needs Python 3.9 or later and nothing else:

```bash
python3 accman-ai/scripts/accman.py analyze accman-ai/examples/sample-data --as-of 2026-12-23 --out out
```

## Limits

- The rules have been tested on made-up data only. They have not been validated on real churn.
- It gives reasons to look, not predictions or probabilities.
- It does not connect to a CRM by itself, send messages, or remember customers between chats.
- It filters text planted in customer data to mislead an AI, but no filter catches everything.
