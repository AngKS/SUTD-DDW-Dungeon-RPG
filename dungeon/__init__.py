"""Dungeon of Order(n) — a terminal ASCII-art RPG for teaching CS fundamentals.

Package layout (what participants edit is marked TODO in each module):

    ui.py          cross-platform terminal helpers (complete)
    art.py         ASCII art + flavour text  -- the THIN, reskinnable theme layer (complete)
    content.py     dungeon DATA: rooms/edges, enemies, items, quiz  -- reskinnable (complete)
    entities.py    OOP: Entity -> Character -> Hero/Enemy, Item -> Weapon/Potion   [TODOs]
    inventory.py   sorting: bubble/insertion/merge/heap (+ comparison counting)     [TODOs]
    exploration.py recursion: count_treasure, solve_relic (Towers of Hanoi)         [TODOs]
    world.py       graph: Vertex / Graph / SearchVertex / SearchGraph               [TODOs]
    traversal.py   graph traversal: Queue, TraverseBFS, TraverseDFS                 [TODOs]
    analysis.py    complexity: empirical operation-counting + Big-O labels          [TODOs]
    engine.py      the game loop that glues it together (complete)

The CS scaffolding (entities/inventory/exploration/world/traversal/analysis) is
theme-independent. All dungeon flavour lives in art.py + content.py, so the game can be
re-skinned (space, cyberpunk, ...) by swapping those two files only.
"""

__version__ = "1.0.0"
