#!/usr/bin/env python3
"""The API check: the change's openapi.yaml is OpenAPI 3.0, each operation has a unique operationId and the spec has
examples; with --covered-in, every operationId also appears in that document, such as flows.md.

    check: python3 "$JUNGLE_WORKFLOW_DIR/../openapi_check.py"                         # on the api step
    check: python3 "$JUNGLE_WORKFLOW_DIR/../openapi_check.py" --covered-in flows.md   # on the flows step

Shared by the api and flows workflows, so it sits in workflows/ beside their folders. A lint by lines, for a team
without an OpenAPI linter: no YAML parser is in the standard library. Swap it for the repo's linter (Spectral,
Redocly) and a breaking-change diff (oasdiff) once the repos have them. It follows the script contract in
jungle-design's reference.md: standard library only; it never prompts, never commits, and changes nothing.
"""
import os
import re
import sys
from collections import Counter
from pathlib import Path

CHANGE_DIR = Path(os.environ["JUNGLE_CHANGE_DIR"])  # changes/<id>: intent.md and the documents the steps wrote
SPEC = CHANGE_DIR / "openapi.yaml"
METHODS = r"get|put|post|delete|patch|options|head|trace"


def problems(covered_in):
    if not SPEC.is_file():
        return [f"There is no {SPEC}: write the spec there, as api.md's *Spec* says."]
    text = SPEC.read_text(errors="ignore")
    found = []
    if not re.search(r"^openapi:\s*['\"]?3\.0\.\d+", text, re.M):
        found.append("The spec's first key must be `openapi: 3.0.x`: the standard is OpenAPI 3.0.")
    if not re.search(r"^paths:", text, re.M):
        found.append("The spec has no top-level `paths:`: add the operations.")
    ops = re.findall(rf"^\s+(?:{METHODS}):\s*$", text, re.M)
    ids = re.findall(r"^\s+operationId:\s*['\"]?([\w.-]+)", text, re.M)
    if len(ids) < len(ops):
        found.append(f"The spec has {len(ops)} operations but {len(ids)} operationIds: give every operation one.")
    found += [f"operationId `{i}` is used {n} times: make each one unique." for i, n in Counter(ids).items() if n > 1]
    if ops and not re.search(r"^\s+examples?:", text, re.M):
        found.append("The spec has no examples: add a request and a response example to each operation.")
    if covered_in:
        doc = CHANGE_DIR / covered_in
        body = doc.read_text(errors="ignore") if doc.is_file() else ""
        found += [f"operationId `{i}` is in no use case in {covered_in}: add a use case that calls it, or remove the operation."
                  for i in dict.fromkeys(ids) if not re.search(rf"(?<![\w.-]){re.escape(i)}(?![\w-])", body)]
    return found


def main():
    args = sys.argv[1:]
    found = problems(args[1] if args[:1] == ["--covered-in"] and len(args) > 1 else None)
    print("\n".join(found) or "ok")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
