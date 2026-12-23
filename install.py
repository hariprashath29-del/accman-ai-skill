#!/usr/bin/env python3
"""Copies the Accman skill to where your AI tools look for skills. Makes no network calls.

  python3 install.py codex            for one tool
  python3 install.py claude gemini    for several
  python3 install.py all              for every tool listed
  python3 install.py codex --project  for the current folder only
"""
import argparse, shutil, sys
from pathlib import Path

# (whole account, current folder). Codex, Gemini CLI and Cursor share .agents/skills
PLACES = {"claude": (".claude/skills", ".claude/skills"), "codex": (".agents/skills", ".agents/skills"), "gemini": (".agents/skills", ".agents/skills"),
          "cursor": (".agents/skills", ".agents/skills"), "copilot": (".copilot/skills", ".github/skills")}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tools", nargs="+", choices=[*PLACES, "all"])
    ap.add_argument("--project", action="store_true", help="install for the current folder instead of your whole account")
    o = ap.parse_args()
    src = Path(__file__).resolve().parent / "accman-ai"
    if not (src / "SKILL.md").is_file():
        sys.exit("Could not find the accman-ai folder next to install.py.")
    tools = list(PLACES) if "all" in o.tools else o.tools
    base = Path.cwd() if o.project else Path.home()
    for place in dict.fromkeys(PLACES[t][o.project] for t in tools):
        dst = base / place / "accman-ai"
        if dst.exists() and not (dst / "SKILL.md").is_file():
            sys.exit(f"{dst} exists but is not a copy of this skill. Move it, then try again.")
        updated = dst.exists()
        # Files are replaced in place. Nothing is deleted.
        shutil.copytree(src, dst, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
        print(f"{'Updated' if updated else 'Installed'} {dst} (for {', '.join(t for t in tools if PLACES[t][o.project] == place)})")
    print("Restart your AI tool, then ask: Show me an Accman demo with the sample data")


if __name__ == "__main__":
    main()
