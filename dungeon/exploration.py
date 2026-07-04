"""Recursion concept module: exploring treasure chambers + the ancient relic puzzle.

Mirrors the Week 3 recursion style (a base case + a recursive case that shrinks the
problem). These are the exact patterns from the course:
  * count_treasure -- tree recursion (sum over a branching structure)
  * solve_relic    -- Towers of Hanoi (Week 3 Cohort CS3, `move_disks`)
"""
from __future__ import annotations


# ======================================================================================
# count_treasure  --  tree recursion                                    [CORE TODO]
# ======================================================================================
def count_treasure(chamber: dict) -> int:
    """Total ALL the gold reachable from `chamber`, including every nested sub-chamber.

    A chamber is a dict:  {"gold": int, "chambers": [ <chamber>, <chamber>, ... ]}
    A chamber's sub-chambers may themselves contain sub-chambers, to any depth.

    Base case: a chamber with an empty "chambers" list contributes just its own gold.
    Recursive case: own gold + the treasure of each sub-chamber.

    Big-O target: O(n) in the total number of chambers.  Concept: tree recursion (Week 3).
    """
    raise NotImplementedError("TODO(rec-treasure): own gold + sum of count_treasure over each sub-chamber")


# ======================================================================================
# solve_relic  --  Towers of Hanoi                                      [CORE TODO]
# ======================================================================================
def solve_relic(n: int, source: str, target: str, auxiliary: str) -> list[str]:
    """Return the ordered list of moves that relocates a stack of `n` rings from the
    `source` peg to the `target` peg, using `auxiliary` as a spare -- moving one ring at a
    time and never placing a larger ring on a smaller one. (Towers of Hanoi, Week 3.)

    Each move is a string exactly like:  "Move ring 3 from A to C."

    Base case: n == 1 -> a single move from source to target.
    Recursive case:
        1. move the top n-1 rings from source to auxiliary (target is the spare),
        2. move ring n from source to target,
        3. move the n-1 rings from auxiliary to target (source is the spare).

    Big-O target: O(2^n) moves.  Concept: recursion (Week 3, `move_disks`).
    """
    raise NotImplementedError("TODO(rec-hanoi): if n==1 one move; else recurse n-1 to aux, move n, n-1 aux->target")
