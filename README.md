# Dungeon of Order(n)

A terminal, ASCII-art text RPG where **you implement the computer-science that makes the
game work.** The dungeon is a *graph*, the loot must be *sorted*, the caves are explored by
*recursion*, and a dragon at the Core only yields to whoever understands *time complexity*.

Built for the SUTD **10.020 Data Driven World** Weeks 1–6 review workshop. The function
names, class style, and notation mirror the course, so it should feel like your problem
sets — just with a dragon.

```
   ____                                        __    ____          _
  |  _ \ _   _ _ __   __ _  ___  ___  _ __    / _|  / __ \ _ __ __| | ___ _ __
  | | | | | | | '_ \ / _` |/ _ \/ _ \| '_ \  | |_  | |  | | '__/ _` |/ _ \ '__|
  | |_| | |_| | | | | (_| |  __/ (_) | | | | |  _| | |__| | | | (_| |  __/ |
  |____/ \__,_|_| |_|\__, |\___|\___/|_| |_| |_|    \____/|_|  \__,_|\___|_|
                     |___/            . . . of  O R D E R ( n )
```

## The idea

You clone this repo and the game **won't run yet** — the core algorithms are stubbed out
with `TODO`s. Your job:

> **Fill in the TODOs → the tests turn green → the dungeon comes alive → you beat the game.**

There are **17 TODOs** grouped by concept. Each one is a small, focused function or method
with a docstring telling you exactly what it must do and its Big-O target. The tests tell
you when you get it right.

## Quickstart

```bash
# 1. clone, then enter the folder
cd ddw-workshop-rpg

# 2. (optional) create a venv and install pytest -- the GAME needs no dependencies
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt

# 3. see the failing TODOs
python -m pytest -q

# 4. try to launch the game (it will tell you what to implement first)
python play.py
```

You only ever edit files in `dungeon/`. Run `python -m pytest` as often as you like.

## How the game teaches each concept

| Concept | In the game | You implement | Course week |
|---|---|---|---|
| **OOP** (classes, encapsulation, inheritance, polymorphism, dunders) | every hero/monster/item is an object; monsters fight differently (polymorphism) | `dungeon/entities.py` | W4–5 |
| **Sorting** (bubble, insertion, merge, heap) | sort the Vault's loot so lookups become O(log n) | `dungeon/inventory.py` | W1–3 |
| **Recursion** | count treasure in nested chambers; solve the Towers-of-Hanoi relic | `dungeon/exploration.py` | W3 |
| **Graphs** (`Vertex`/`Graph`, adjacency list) | the dungeon map *is* a graph; rooms are vertices, doors are edges | `dungeon/world.py` | W6 |
| **Graph traversal** (BFS + DFS) | BFS auto-travels the shortest route; DFS maps the whole dungeon | `dungeon/traversal.py` | W6 |
| **Time/space complexity** (O, o, Θ, Ω) | the Oracle drills asymptotic notation; the Vault measures your sort's real growth | `dungeon/analysis.py` | W2 |

## Where the TODOs are

Search the code for `SOLUTION-START` or run:

```bash
python scripts/make_starter.py --list
```

Recommended order (each unlocks more of the game):

1. **OOP** — `entities.py`: `is_alive`, `take_damage`, `Item.__lt__`, `Slime.take_damage`
2. **Graph** — `world.py`: `add_neighbour`, `add_edge`, `get_neighbours_ids`
   *(after these two groups the dungeon boots and you can walk around)*
3. **Sorting** — `inventory.py`: `bubble_sort`, `insertion_sort`, `merge_sort`, (`heapsort` bonus)
4. **Recursion** — `exploration.py`: `count_treasure`, `solve_relic`
5. **Traversal** — `traversal.py`: `search_from` (BFS), `dfs_visit` (DFS)
6. **Complexity** — `analysis.py`: `classify_complexity`, `asymptotic_relation`

## Running the tests

```bash
python -m pytest -q                       # all of it
python -m pytest tests/test_world.py -q    # one concept
python -m pytest -k bfs -q                 # one topic
```

Green means the concept is correct **and** that part of the game now works. When all 97
tests pass, `python play.py` is fully playable — go slay the Order-Dragon.

## Project layout

```
play.py                 launch the game (python play.py [--demo] [--no-color])
dungeon/
  entities.py   [TODO]  OOP class hierarchy
  inventory.py  [TODO]  sorting algorithms (the Vault)
  exploration.py[TODO]  recursion (treasure + relic)
  world.py      [TODO]  graph: Vertex / Graph / SearchGraph
  traversal.py  [TODO]  BFS + DFS
  analysis.py   [TODO]  complexity: empirical + limit-based notation
  engine.py             the game loop (complete -- don't edit)
  art.py, content.py    ASCII art + dungeon data (the re-skinnable theme layer)
  ui.py                 cross-platform terminal helpers
tests/                  pytest suite -- your green-check feedback loop
scripts/make_starter.py regenerate the starter from a solution
docs/                   research notes + cheat sheet
```

Standard library only (Python 3.10+). Works on macOS, Linux, and Windows terminals.
