r"""ASCII art + flavour text. This is the THIN, cosmetic theme layer.

To re-skin the game (space station, cyberpunk net-dive, ...), swap this file and
content.py. No CS logic lives here -- only strings keyed by neutral names that the
engine looks up. Everything is 7-bit ASCII so it renders in any terminal.
"""
from __future__ import annotations

TITLE = r"""
   ____                                        __    ____          _
  |  _ \ _   _ _ __   __ _  ___  ___  _ __    / _|  / __ \ _ __ __| | ___ _ __
  | | | | | | | '_ \ / _` |/ _ \/ _ \| '_ \  | |_  | |  | | '__/ _` |/ _ \ '__|
  | |_| | |_| | | | | (_| |  __/ (_) | | | | |  _| | |__| | | | (_| |  __/ |
  |____/ \__,_|_| |_|\__, |\___|\___/|_| |_| |_|    \____/|_|  \__,_|\___|_|
                     |___/            . . . of  O R D E R ( n )
        a text RPG where the dungeon is a graph and the loot must be sorted
"""

GAME_OVER = r"""
     _____                         ____
    / ____|                       / __ \
   | |  __  __ _ _ __ ___   ___  | |  | |_   _____ _ __
   | | |_ |/ _` | '_ ` _ \ / _ \ | |  | \ \ / / _ \ '__|
   | |__| | (_| | | | | | |  __/ | |__| |\ V /  __/ |
    \_____|\__,_|_| |_| |_|\___|  \____/  \_/ \___|_|
"""

VICTORY = r"""
    __     ___      _                   _
    \ \   / (_) ___| |_ ___  _ __ _   _| |
     \ \ / /| |/ __| __/ _ \| '__| | | | |
      \ V / | | (__| || (_) | |  | |_| |_|
       \_/  |_|\___|\__\___/|_|   \__, (_)
                                  |___/
      The Core is cleansed. The dungeon's order is restored.
"""

# --- creatures (keyed by the `art` field in content.py) -------------------------------

CREATURES = {
    "goblin": r"""
        ,      ,
       /(.-""-.)\
   |\  \/      \/  /|
   | \ / =.  .= \ / |
    \( \   o\/o   / )/
     \_, '-/  \-' ,_/
       /   \__/   \
       \ \__/\__/ /       a GOBLIN skitters out, clutching stolen loot
     ___\ \|--|/ /___
   /`    \      /    `\
""",
    "skeleton": r"""
          .-.
         (o.o)
          |=|
         __|__
       //.=|=.\\
      // .=|=. \\
      \\ .=|=. //          a SKELETON rattles up from the bone-pile
       \\(=|=)//
        (:| |:)
         || ||
         () ()
""",
    "slime": r"""
        _________
      /           \
     |   ~     ~   |
     |    _____    |         a GREEN SLIME oozes toward you (it divides when hit!)
      \  \_____/  /
       \_________/
      ~squelch~ ~squelch~
""",
    "dragon": r"""
                     __        __
                    /  \.--./  \
                   / .-.    .-. \
                  |  /o \  / o\  |
                  | |    ||    | |
                   \ \   \/   / /
              /\    '.___/\___.'    /\
             /  \___/  \    /  \___/  \
            (          |    |          )
             \    THE ORDER-DRAGON    /       O(n^2) breath. Sort or be sorted.
              '.__              __.'
                  `""--.__.--""`
""",
    "rat": r"""
       (\_/)
      =(o.o)=   __        a CAVE RAT, small but quick
       (")(")-"`  `
""",
}

# --- scenery --------------------------------------------------------------------------

TREASURE = r"""
       .-=========-.
       \'-=======-'/
       _|   .=.   |_
      ((|  {{1}}  |))       a treasure chest hums with sorted gold
       \|   /|\   |/
        \__ '`' __/
          `-----`
"""

DOORWAY = r"""
     .-------------.
     |  .-------.  |
     |  |       |  |
     |  |  ==>  |  |     an archway leads onward
     |  |       |  |
     |__|_______|__|
"""

HERO = r"""
        .-""-.
       / .--. \
      | |    | |
      | |    | |      you, the ORDERED ONE
       \ '--' /
     .--`----`--.
    /  |      |  \
"""

# --- flavour text ---------------------------------------------------------------------

INTRO = [
    "The Dungeon of Order(n) was once a place of perfect structure:",
    "every room reachable, every vault sorted, every path the shortest it could be.",
    "",
    "Then the ORDER-DRAGON came. It shuffled the vaults into chaos, tangled the",
    "corridors into an unsearchable mess, and coiled itself around the Core.",
    "",
    "You are the Ordered One. Armed with algorithms, you descend to set it right.",
]

HINTS = [
    "TIP: rooms are VERTICES and doors are EDGES -- the dungeon is a graph.",
    "TIP: the vault is unsorted. A good sort turns chaos into O(log n) lookups.",
    "TIP: BFS finds the SHORTEST path to the exit. DFS explores every corner.",
    "TIP: fewer comparisons = faster. Watch the operation counter in the vault.",
]


def creature(key: str) -> str:
    return CREATURES.get(key, CREATURES["rat"])
