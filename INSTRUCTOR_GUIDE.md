# Instructor Guide — *Dungeon of Order(n)* (2-hour workshop)

A review of **10.020 Data Driven World, Weeks 1–6** disguised as building a text RPG.
Participants clone a starter, fill in 17 focused `TODO`s across six CS concepts, watch the
test suite go green, and end up with a game they can actually play.

---

## 0. Before the session (setup)

**Two branches:**
- `main` — the **starter** participants clone (algorithms stubbed with `TODO`s).
- `solution` — the **complete** reference (for your demo and as the answer key).

**Distribute without leaking answers:** push only `main`, or delete the `solution` branch
on the remote. Locally you keep `solution` for the demo. To rebuild the starter from a
solution at any time: `git checkout solution && python scripts/make_starter.py` produces
the stubbed files (commit them to `main`).

**Requirements:** Python 3.10+. The game needs **no packages**. Only the tests need
`pytest` (`pip install -r requirements-dev.txt`). Confirm on your projector machine:
```bash
git checkout solution
python play.py --demo          # the attract-mode playthrough you will show
python -m pytest -q            # 97 passed
```
Tip: a larger terminal font + `--no-color` if your projector washes out ANSI colours.

---

## 1. Run-of-show (120 min)

| Time | Segment | What you do | Objective |
|-----:|---------|-------------|-----------|
| 0:00–0:08 | **Hook / demo** | Run `python play.py --demo` on the `solution` branch. Let them watch a full playthrough: DFS map, a Goblin fight, sorting the Vault + the live complexity read-out, the Hanoi relic, BFS travel, the boss capstone, victory. | Motivate: "every one of those effects is a CS concept you'll implement." |
| 0:08–0:15 | **Orientation** | Clone `main` together. Show `python -m pytest -q` (97 failures), `python play.py` (onboarding screen), and `python scripts/make_starter.py --list` (the 17 TODOs). Explain the loop: *edit `dungeon/` → run pytest → green → game works.* | Everyone can run tests + find TODOs. |
| 0:15–0:35 | **Act I — OOP + Graph** | Live-code `Entity.take_damage`/`is_alive` together (encapsulation), then let them do `Item.__lt__`, `Slime.take_damage`, and the three graph methods. **Milestone:** once graph builds, `python play.py` boots into the dungeon. | Classes, `@property`, inheritance, polymorphism, `__lt__`; adjacency-list graph. |
| 0:35–0:55 | **Act II — Sorting + Recursion** | They implement `bubble/insertion/merge_sort` and `count_treasure`/`solve_relic`. Point out that the sorts compare with `<`, so they reuse the `Item.__lt__` from Act I. | Sorting mechanics; recursion (tree + Hanoi). |
| 0:55–1:20 | **Act III — Traversal + Complexity** | `search_from` (BFS) and `dfs_visit` (DFS); then `classify_complexity` and `asymptotic_relation`. Open the Vault in-game to show measured growth; use the Oracle (`o`) to drill O/o/Θ/Ω. | BFS/DFS; asymptotic notation (the limit definitions). |
| 1:20–1:45 | **Play + bonus** | All 97 tests should pass. They play their own build, beat the Order-Dragon, and attempt bonus `heapsort`. Roam the room. | Consolidation; reward. |
| 1:45–2:00 | **Wrap-up** | Walk the concept→week map (below). Revisit the boss capstone: why O(n log n) beats O(n²) at n=10⁴. Point to `docs/CHEATSHEET.md` linking each TODO to its problem set. | Tie the game back to the exam-relevant material. |

Timing is deliberately padded — if a group is fast, push them to the bonus `heapsort`, to
re-skinning the theme (edit `art.py`/`content.py`), or to reaching a Lv.5 hero.

---

## 2. Concept → TODO map (the 17 TODOs)

| # | TODO id | File · symbol | Concept | Course |
|--:|---------|---------------|---------|--------|
| 1 | `oop-is-alive` | `entities.py` · `Entity.is_alive` | read-only `@property` | W4 |
| 2 | `oop-take-damage` | `entities.py` · `Entity.take_damage` | encapsulation / clamping | W4 |
| 3 | `oop-item-lt` | `entities.py` · `Item.__lt__` | `__lt__` dunder (→ sorting) | W4–5 |
| 4 | `oop-slime-resist` | `entities.py` · `Slime.take_damage` | override + `super()` (polymorphism) | W5 |
| 5 | `sort-bubble` | `inventory.py` · `bubble_sort` | bubble sort, early-exit | W1 |
| 6 | `sort-insertion` | `inventory.py` · `insertion_sort` | insertion sort | W1 |
| 7 | `sort-merge` | `inventory.py` · `merge_sort` | merge sort (divide & conquer) | W3 |
| 8 | `sort-heap` *(bonus)* | `inventory.py` · `heapsort` | heapsort via max-heap | W2 |
| 9 | `rec-treasure` | `exploration.py` · `count_treasure` | tree recursion | W3 |
| 10 | `rec-hanoi` | `exploration.py` · `solve_relic` | Towers of Hanoi | W3 |
| 11 | `graph-add-neighbour` | `world.py` · `Vertex.add_neighbour` | adjacency list | W6 |
| 12 | `graph-add-edge` | `world.py` · `Graph.add_edge` | graph construction | W6 |
| 13 | `graph-neighbours-ids` | `world.py` · `Graph.get_neighbours_ids` | adjacency query | W6 |
| 14 | `bfs-search` | `traversal.py` · `TraverseBFS.search_from` | BFS (queue, colours, d, parent) | W6 |
| 15 | `dfs-visit` | `traversal.py` · `TraverseDFS.dfs_visit` | recursive DFS (d/f times) | W6 |
| 16 | `bigo-classify` | `analysis.py` · `classify_complexity` | empirical growth → O(...) | W2 |
| 17 | `bigo-relation` | `analysis.py` · `asymptotic_relation` | limit test → o/Θ/ω | W2 |

**Core vs bonus:** #8 (`heapsort`) is the only bonus. The other 16 are the core arc and are
each individually testable. A participant who runs out of time can skip `heapsort` and still
finish the game (they just don't get a 4th sorting spell).

---

## 3. Complexity is drilled *repeatedly* (not one minigame)

Per the course's "Analysing Computation Time" material, the notation is defined with
**limits** and reinforced throughout:

- **The Oracle (`o`)** — a recurring riddle bank in `content.BIGO_QUESTIONS` covering the
  limit definitions (`O` = `lim sup f/g < ∞`, `o` = `lim f/g = 0`, `Θ` = both, `Ω` = lower),
  code→Θ classification, best/worst case, and **space** complexity. Ask it anytime.
- **The Vault read-out** — after each sort, the game *measures* real comparison counts at
  n = 10…160 and asks `classify_complexity` to name the growth, then compares to the
  course's table. This is the empirical, count-the-operations method from the notebooks.
- **`asymptotic_relation`** — implements the limit test directly (ratio → 0 / const / ∞).
- **The boss capstone** — to strike first at the Order-Dragon, the player must pick the
  O(n log n) sort over O(n²) for n = 10⁴. Efficiency literally wins the fight.

Talking point for the wrap-up: the Vault shows *why* empirical counting can't separate `n`
from `n log n` (the log factor hides in the numbers) — which is exactly why the course also
teaches the formal limit definitions.

---

## 4. Common pitfalls (and quick nudges)

- **`take_damage` goes negative** → nudge toward `max(0, …)`. Test: `test_take_damage_never_goes_negative`.
- **`Item.__lt__` returns the wrong bool / forgets the type check** → compare `self._value < other._value`; return `NotImplemented` for non-Items.
- **Sorts return a new list instead of sorting in place** → the course style (and the tests)
  require in-place + `return None`. `test_sorts_numbers` checks `result is None`.
- **`merge_sort` compares with a custom key** → it must use `<` only, so it works on `Item`s.
- **`solve_relic` string format** → must match exactly `"Move ring N from X to Y."` (capital M, trailing period). Test shows the exact sequence.
- **BFS uses a stack / DFS uses a queue** → BFS is FIFO (`Queue`), DFS is recursive.
- **BFS forgets to reset colours** → re-running from a new start must re-initialise; the
  provided `get_shortest_path` calls `search_from` fresh each time.
- **DFS increments `time` in the wrong place** → discovery `d` before recursing, finish `f`
  after. `test_dfs_parenthesis_nesting` catches ordering mistakes.
- **`classify_complexity` off-by-a-bucket** → it assumes sizes ~double; the ratio thresholds
  are in the docstring. If a real sort misclassifies, check the loop bounds first.
- **British spelling** → the graph API is `colour`, `neighbour`, `neighbours` (course style).

---

## 5. Solution notes

- The complete implementations live on the `solution` branch. Each is intentionally short
  (2–15 lines) and matches the course's idioms (e.g. `merge_sort`'s split/merge is the
  Week-3 `mergesort`; BFS uses the list-backed `Queue` and white/grey/black colours).
- To show a single solution during the session: `git show solution:dungeon/traversal.py`.
- `python scripts/make_starter.py --list` prints all TODO ids and their files.
- Everything is theme-independent except `art.py` (ASCII art) and `content.py` (rooms,
  monsters, items, quiz). Swap those two to re-skin to space/cyberpunk — the CS scaffolding
  and tests are untouched. Good "if you finish early" challenge.

---

## 6. If something breaks live

- **Game won't start after Act I** → they haven't finished `graph-add-edge`/`graph-add-neighbour`; the onboarding screen names the missing piece.
- **A feature raises "not implemented yet"** in-game → that's by design; it names the exact TODO. Implement it, re-run.
- **ANSI colour codes showing as garbage** → run with `--no-color`, or set `NO_COLOR=1`.
- **`pytest` not found** → `pip install -r requirements-dev.txt` (only dependency).
