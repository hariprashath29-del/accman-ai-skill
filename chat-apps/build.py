#!/usr/bin/env python3
"""Rebuilds accman-all-in-one.md from the skill. Run it after changing the skill."""
import re
from pathlib import Path

here = Path(__file__).resolve().parent
skill = here.parent / "accman-ai"
NAMES = {"customer-data-schema": "Customer data", "risk-framework": "Signals, limits and labels", "report-format": "The report", "playbooks": "Playbooks"}
body = re.sub(r"\A---.*?---\s*", "", (skill / "SKILL.md").read_text("utf-8"), flags=re.S)
body = body[:body.index("## Reference files")].rstrip().replace("scripts/accman.py", "accman.py")
body = re.sub(r"`references/([\w-]+)\.md`", lambda m: f"the {NAMES[m[1]]} section below", body)
body = body.replace("`assets/templates/`", "the Customer data section (write the blank CSV files yourself)").replace("`examples/sample-data/`", "a small made-up example")
left = re.findall(r"`(?:references|assets|examples)/[^`]*`", body)
if left:
    raise SystemExit(f"These paths do not exist in a chat app, so reword them here: {left}")
intro = "These are your working instructions for this conversation. The user attached them so you can act as their AI account manager. If `accman.py` is attached too and you can run Python, use it as described. Other attached files are customer data.\n\n"
refs = "\n\n".join((skill / "references" / f"{n}.md").read_text("utf-8").strip() for n in NAMES)
refs = refs.replace(" Blank templates are in `assets/templates/`.", "").replace("\n## ", "\n### ").replace("\n# ", "\n## ")
(here / "accman-all-in-one.md").write_text(intro + body + "\n\n#" + refs + "\n", "utf-8")
print("Wrote chat-apps/accman-all-in-one.md")
