#!/usr/bin/env python3
"""The Karate check: `jungle gate --only tests --expect pass` (only tests changed, and the unit tests still pass), then
every UC-n heading in the change's flows.md has a `Scenario` named with it in a .feature file on the change's branch.

    check: python3 "$JUNGLE_WORKFLOW_DIR/karate_check.py"

It doesn't run the Karate scenarios: they need a running service, so CI runs them against an environment. It follows
the script contract in jungle-design's reference.md: standard library only; it never prompts, never commits, and
changes nothing outside the worktree.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

CHANGE_DIR = Path(os.environ["JUNGLE_CHANGE_DIR"])  # changes/<id>: intent.md and the documents the steps wrote
BASE = os.environ.get("JUNGLE_BASE", "HEAD")        # the commit before the step


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout


def problems():
    gate = subprocess.run(["jungle", "gate", "--only", "tests", "--expect", "pass"], capture_output=True, text=True)
    if gate.returncode:
        return [(gate.stdout + gate.stderr).strip()]
    flows = CHANGE_DIR / "flows.md"
    ucs = list(dict.fromkeys(re.findall(r"^#{2,4}\s*UC-(\d+)\b", flows.read_text(), re.M))) if flows.is_file() else []
    if not ucs:
        return [f"{flows} has no `### UC-n` use cases to write scenarios for: the design phase must run first."]
    # The .feature files on the change's branch, as the gate staged them: since the commit before the intent was added.
    adds = git("log", "--diff-filter=A", "--format=%H", "--", f"{CHANGE_DIR}/intent.md").split()
    start = f"{adds[-1]}^" if adds and git("rev-parse", "-q", "--verify", f"{adds[-1]}^") else BASE
    files = [f for f in git("diff", "--cached", "-z", "--no-renames", "--name-only", start, "--", "*.feature").split("\0")
             if f and Path(f).is_file()]
    if not files:
        return ["No .feature file changed: write the Karate scenarios, one per use case in flows.md."]
    names = "\n".join(ln for f in files for ln in Path(f).read_text(errors="ignore").splitlines()
                      if re.match(r"\s*Scenario( Outline)?:", ln))
    missing = [f"UC-{n}" for n in ucs if not re.search(rf"\bUC-0*{n}(?!\d)", names)]
    return [f"No Scenario is named with {', '.join(missing)}: write one per use case, its ID first in the name."] if missing else []


def main():
    found = problems()
    print("\n".join(found) or "ok")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
