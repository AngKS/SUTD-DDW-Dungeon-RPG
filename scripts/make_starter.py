#!/usr/bin/env python3
"""Generate the participant STARTER from the reference solution.

The reference modules mark each participant-implemented block like this:

        # SOLUTION-START oop-take-damage | set _hp to max(0, _hp - amount)
        self._hp = max(0, self._hp - amount)
        # SOLUTION-END oop-take-damage

This script replaces every such block (markers included) with a single stub:

        raise NotImplementedError("TODO(oop-take-damage): set _hp to max(0, _hp - amount)")

keeping the surrounding docstrings/signatures intact, so the starter still imports and the
tests fail *only* at the unimplemented TODOs.

Usage:
    python scripts/make_starter.py            # stub the dungeon/ package IN PLACE
    python scripts/make_starter.py --list     # just list the TODOs found, change nothing
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PKG = REPO / "dungeon"

# non-greedy body match between matching START/END markers with the same id
BLOCK = re.compile(
    r"^([ \t]*)# SOLUTION-START (\S+)(?: \| (.*?))?[ \t]*\n"
    r".*?"
    r"^[ \t]*# SOLUTION-END \2[ \t]*\n",
    re.DOTALL | re.MULTILINE,
)


def stub_text(source: str, found: list[str]) -> str:
    def repl(m: re.Match) -> str:
        indent, todo_id, hint = m.group(1), m.group(2), (m.group(3) or "implement this")
        found.append(todo_id)
        hint = hint.replace('"', "'")
        return f'{indent}raise NotImplementedError("TODO({todo_id}): {hint}")\n'

    return BLOCK.sub(repl, source)


def main(argv: list[str]) -> int:
    list_only = "--list" in argv[1:]
    total = 0
    for path in sorted(PKG.glob("*.py")):
        source = path.read_text()
        found: list[str] = []
        new = stub_text(source, found)
        if not found:
            continue
        total += len(found)
        print(f"{path.relative_to(REPO)}: {len(found)} TODO(s) -> {', '.join(found)}")
        if not list_only:
            path.write_text(new)
    action = "found" if list_only else "stubbed"
    print(f"\n{action} {total} TODO block(s).")
    if not list_only:
        print("The dungeon/ package is now the STARTER. Run `python -m pytest` to see the "
              "failing TODOs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
