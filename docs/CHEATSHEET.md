# Cheat Sheet — TODO ↔ course material

Each game TODO maps to something you already did in the 10.020 problem sets. If you're
stuck, re-open that notebook.

## OOP — `dungeon/entities.py`  (Week 4–5)
Problem sets: `Week04_Cohort/Homework` (`RacingCar`, `Fraction`, `Stack`, `RobotTurtle`),
`Week05_Cohort` (`GeometricObject`, `Fraction → MixedFraction`).
- Private attribute + getter: `self._x` with `@property def x(self): return self._x`.
- Validated setter: `@x.setter` with an `isinstance` / range check.
- `is_alive` — a read-only `@property` (like `RacingCar.is_finished`, `Stack.is_empty`).
- `take_damage` — mutate the private field through a method; clamp with `max(0, …)`.
- `Item.__lt__` — exactly like `Fraction.__lt__`: compare the relevant attribute.
- `Slime.take_damage` — override a parent method and call `super().take_damage(...)`
  (like `MixedFraction` overriding `__str__`).

## Sorting — `dungeon/inventory.py`  (Week 1–3)
Problem sets: `Week01_Cohort` (`bubble_sort`, `insertion_sort`), `Week02_Cohort`
(`heapsort`, `max_heapify`), `Week03_Cohort` (`mergesort`).
Notes: `sorting-algorithms/bubble-sort`, `divide-and-conquer/merge-sort`.
- `bubble_sort` — swapped-flag version with shrinking `n` (Week 1 "V4"): O(n) best, O(n²) worst.
- `insertion_sort` — `for i in range(1, n): j = i; while j > 0 and array[j] < array[j-1]: swap; j -= 1`.
- `merge_sort` — `mid = len//2; left = array[:mid]; right = array[mid:]`; recurse; merge back.
- `heapsort` *(bonus)* — `build_max_heap`, then swap root to the end and `max_heapify` the front.

## Recursion — `dungeon/exploration.py`  (Week 3)
Problem sets: `Week03_Cohort` (factorial, palindrome, **Towers of Hanoi `move_disks`**),
`Week03_Homework` (fibonacci, gcd).
- `count_treasure` — base case = no sub-chambers; recursive case = own gold + sum over children.
- `solve_relic` — the `move_disks` pattern: move n−1 to spare, move ring n, move n−1 onto it.

## Graphs — `dungeon/world.py`  (Week 6)
Problem sets: `Week06_Cohort` (`Vertex`, `Graph`, `SearchVertex`, `SearchGraph`).
Notes: `graph-traversal/basics-graph`.
- `Vertex.add_neighbour` — `self.neighbours[neighbour_vertex] = weight` (adjacency list = dict).
- `Graph.add_edge` — ensure both vertices exist, then `start.add_neighbour(end, weight)`.
- `get_neighbours_ids` — look up the vertex, return the `id_` of each neighbour.
- British spelling throughout: `colour`, `neighbour`, `neighbours`.

## Graph traversal — `dungeon/traversal.py`  (Week 6)
Problem sets: `Week06_Cohort` (`TraverseBFS`), `Week06_Homework` (`TraverseDFS`, `dfs_visit`).
Notes: `graph-traversal/bfs`, `graph-traversal/dfs`.
- `search_from` (BFS) — reset white; grey the start (`d = 0`); `Queue`; for each white
  neighbour set grey, `d = current.d + 1`, `parent = current`, enqueue; finish black.
- `dfs_visit` (DFS) — `time++` → `d`, grey, recurse into white neighbours (set `parent`),
  black, `time++` → `f`.

## Complexity — `dungeon/analysis.py`  (Week 2)
Notes: `heap-complexity/computation-time`.
The course defines the notation with **limits**:

| symbol | meaning | limit test | analogy |
|---|---|---|---|
| `O(g)`  | upper bound       | `lim sup f/g < ∞` | `f ≤ g` |
| `o(g)`  | strict upper      | `lim f/g = 0`     | `f < g` |
| `Θ(g)`  | tight bound       | `O(g)` **and** `g = O(f)` | `f = g` |
| `Ω(g)`  | lower bound       | `∃ c,x₀: f ≥ c·g` | `f ≥ g` |
| `ω(g)`  | strict lower      | `lim g/f = 0`     | `f > g` |

Worked example (from the notes): `x² + 100x + 10 = O(x²)` because
`lim sup (x²+100x+10)/x² = 1 < ∞`.

- `classify_complexity` — empirical: when `n` doubles, does work stay (`O(1)`), double
  (`O(n)`), or quadruple (`O(n²)`)? Average the count ratios and bucket.
- `asymptotic_relation` — formal: watch the ratio `f/g` trend to 0 (`o`), a constant (`Θ`),
  or ∞ (`ω`).

Course complexity table (drilled by the Oracle):

| algorithm | best (sorted) | worst (random) | space |
|---|---|---|---|
| bubble / insertion | O(n) | O(n²) | O(1) |
| merge sort | O(n log n) | O(n log n) | O(n) |
| heapsort | O(n log n) | O(n log n) | O(1) |
