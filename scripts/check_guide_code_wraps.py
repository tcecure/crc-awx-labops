#!/usr/bin/env python3
r"""Keep pasteable command lines in the lab guides short enough not to wrap.

The PDFs are rendered with WeasyPrint, which wraps a long code line at the last
break opportunity — often a hyphen. "PXX-SANITIZED" then renders as "PXX-" +
"SANITIZED", and the text a student copies out of the PDF comes back as
"PXXSANITIZED": a silently failed lab. Roughly 78 characters fit the code column,
so any longer command line is a copy/paste hazard.

Only command lines inside fenced code blocks are checked. Prose and the sample
data tables are read, not pasted, so they may wrap.

Usage: check_guide_code_wraps.py docs/*-Lab-Completion-Guide.md
"""
from __future__ import annotations

import sys
from pathlib import Path
import re

MAX_WIDTH = 78
# A line a student pastes into PowerShell: an assignment, a pipeline
# continuation, or a Verb-Noun cmdlet call.
COMMAND = re.compile(r"^\s*(?:\$|[A-Za-z]+-[A-Za-z]+[ |]|[a-z]+\.(?:msc|exe))")
# Code fences also appear inside blockquote callouts, as "> ```powershell".
QUOTE = re.compile(r"^\s*(?:>\s?)+")


def unquote(line: str) -> str:
    return QUOTE.sub("", line)


def offenders(md: str) -> list[tuple[int, int, str]]:
    found: list[tuple[int, int, str]] = []
    in_block = False
    for number, line in enumerate(md.splitlines(), 1):
        if unquote(line).strip().startswith("```"):
            in_block = not in_block
            continue
        text = unquote(line).rstrip()
        if in_block and COMMAND.match(text) and len(text) > MAX_WIDTH:
            found.append((number, len(text), text.strip()))
    return found


def main(paths: list[str]) -> int:
    total = 0
    for path in paths:
        for number, width, text in offenders(Path(path).read_text(encoding="utf-8")):
            print(f"{path}:{number}: {width} chars wraps in the PDF: {text[:70]}...")
            total += 1
    print("command lines fit the PDF column" if not total else f"{total} hazard(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
