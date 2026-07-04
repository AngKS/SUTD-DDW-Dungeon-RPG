#!/usr/bin/env python3
"""Dungeon of Order(n) -- entry point.

    python play.py            play the game (needs the TODOs implemented)
    python play.py --demo     watch a scripted attract-mode playthrough (for the projector)
    python play.py --no-color plain output (no ANSI colour)

The --demo playthrough is what the instructor shows at the START of the workshop, running
the reference solution end to end. It requires the concept modules to be implemented, so
run it from the completed `solution` branch (see INSTRUCTOR_GUIDE.md).
"""
from __future__ import annotations

import sys

from dungeon import ui
from dungeon.engine import Game, play

# A full scripted playthrough that showcases every concept and beats the boss.
# Combat auto-resolves in demo mode, so this script only contains navigation, minigame,
# and Oracle answers (all three Oracle riddles here answer with option 1).
DEMO_SCRIPT = [
    "x",            # entrance: map the dungeon with DFS
    "o", "1",       # entrance: consult the Oracle (little-o definition)
    "m", "hall",    # move to the Grand Hall -> auto-fight the Goblin
    "t", "vault",   # BFS auto-travel to the Vault
    "a", "3",       # sort the vault with merge_sort ...
    "1",            #   ... then answer the growth Oracle (Theta definition)
    "t", "gallery", # travel to the Gallery -> auto-fight the Goblin
    "a",            # search for treasure (recursion)
    "t", "cavern",  # travel to the Cavern -> auto-fight the Skeleton
    "a",            # examine the ancient relic (Towers of Hanoi)
    "t", "core",    # travel to the Core -> capstone riddle + boss
    "1",            # capstone answer (merge_sort is O(n log n))
]


def main(argv: list[str]) -> int:
    args = set(argv[1:])
    if "--no-color" in args or "--no-colour" in args:
        ui.set_colour_enabled(False)
    if "--demo" in args or "--attract" in args:
        ui.AUTO = True
        ui.feed_script(DEMO_SCRIPT)
        Game().start()
        return 0
    play()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
