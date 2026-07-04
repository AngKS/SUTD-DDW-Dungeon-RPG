# Research Notes — matching the game to SUTD 10.020 Data Driven World

These notes record the exact course conventions extracted from the Week 1–6 problem-set
notebooks (`SUTD-10.020-Data-Driven-World/Week0X_{Cohort,Homework,Extra}.ipynb`) and the
2023 course notes site. The game's API deliberately mirrors these so the workshop feels
native to students who took the course.

## Week → topic map (from the syllabus)

| Week | Topic | Key artefacts |
|------|-------|---------------|
| 01 | Python revision + sorting | `bubble_sort`, `insertion_sort` (in-place, ascending) |
| 02 | Analysing programs | binary max/min heap, `heapsort`, **empirical** timing with `time.time()` |
| 03 | Divide & conquer + recursion | `mergesort` (recursive, in-place), quicksort (Lomuto), factorial, Towers of Hanoi, gcd |
| 04 | OOP + linear data structures | `RacingCar`, `Fraction`, `Stack`, `Queue`, `Coordinate`, `RobotTurtle`, `TurtleWorld` |
| 05 | Inheritance + intro to graph | `GeometricObject→Circle/Rectangle`, `Fraction→MixedFraction`, `Queue→Deque` |
| 06 | Graph traversal | `Vertex`/`Graph`/`SearchVertex`/`SearchGraph`, `TraverseBFS`, `TraverseDFS`, topological sort |

## Conventions the game mirrors

### Style
- `snake_case` functions/vars, `PascalCase` classes.
- Type hints everywhere; `Number: TypeAlias = int | float`; `list[int|float]`; explicit `-> None`.
- `from __future__ import annotations` for forward refs.
- **British spelling** in graph code: `colour`, `neighbour`, `neighbours`.
- No docstrings in the course (specs live in markdown). The **starter** adds docstrings on
  purpose — they carry the TODO spec + Big-O target. (Documented deviation.)

### OOP (W4–W5)
- Private attributes use a single leading underscore: `self._name`.
- `@property` getter + `@x.setter` setter, with validation (`isinstance`, range checks).
- `assert isinstance(...)` precondition checks in `__init__`.
- Computed boolean properties are adjectives with no `get_`: `is_empty`, `is_alive`.
- Value-returning helpers use `get_`: `get_weight`.
- Dunders taught: `__init__`, `__str__` (f-strings), `__add__`, `__sub__`, `__mul__`,
  `__eq__`, `__lt__`, `__le__`, `__gt__`, `__ge__`. `__lt__` **is** taught (Fraction, Vertex)
  → the game ties sorting to `__lt__`.
- Inheritance via `super().__init__(...)`, method override, class-level attrs (`VALID_COLOURS`).

### Sorting (W1–W3)
- `bubble_sort(array)` / `insertion_sort(array)` — in-place, ascending, return `None`.
  Optimised bubble uses a `swapped` flag and shrinking `n`.
- Comparison counting: increment a `counter` before the `if` compare. Used to teach cost.
- `mergesort(array)` — recursive, in-place: `mid = len//2; left=array[:mid]; right=array[mid:]`.
- `heapsort` — max-heap in place, or min-heap returning a new list. Index helpers
  `left_of(i)=2i+1`, `right_of(i)=(i+1)*2`, `parent_of(i)=(i-1)//2`, `max_heapify(a, i, size)`.

### Complexity (W2) — IMPORTANT
- The course does **not** drill Big-O notation in the problem sets. It teaches cost
  **empirically**: count comparisons, time with `time.time()`, plot vs `n·log2(n)` / `10^n`.
- Space complexity and best/avg/worst are **not** covered in the problem sets.
- The game therefore anchors its complexity minigame in **operation counting + empirical
  growth** (the course's actual method), and layers Big-O *labels* on top as vocabulary.

### Recursion (W3)
- Public wrapper calls inner recursive helper with accumulator/index args
  (`palindrome→is_palindrome`, `sum_arr→sum_iter`, `mergesort→mergesort_recursive`).
- Verbatim course examples reused as game puzzles: Towers of Hanoi (`move_disks`), tree sum.

### Graph (W6) — exact API mirrored in `dungeon/world.py` and `dungeon/traversal.py`
- `Vertex`: `self.id_`, `self.neighbours: dict[Vertex, Number]`; `add_neighbour(neighbour_vertex, weight=0)`,
  `get_neighbours_list()`, `get_weight(neighbour_vertex)`, `@property id`, `__eq__`, `__lt__`, `__hash__`, `__str__`.
- `Graph`: `self.vertices: dict[str, Vertex]`; `_create_vertex(id_)`, `add_vertex(id_)`, `get_vertex(id_)`,
  `add_edge(start_v, end_v, weight=0)`, `get_neighbours_ids(id_)`, `__iter__`, `@property num_vertices`.
- `SearchVertex(Vertex)`: adds `_colour="white"`, `_d=sys.maxsize`, `_f=sys.maxsize`, `_parent=None`
  with property/setters `colour`, `d`, `f`, `parent`.
- `SearchGraph(Graph)`: overrides `_create_vertex` to build `SearchVertex`.
- `TraverseGraph`: `__init__(self, g)`, `self.graph=g`, `clear_vertices()`, `__iter__`, `__len__`.
- `TraverseBFS(TraverseGraph)`: `search_from(start)` — iterative, list-backed `Queue`
  (`enqueue`/`dequeue` via `pop(0)`), colours white/grey/black, `d`, `parent`; plus
  `get_shortest_path(start, dest)` and recursive `get_path(start, dest, result)`.
- `TraverseDFS(TraverseGraph)`: `__init__` adds `self.time=0`; `search()`, recursive `dfs_visit(vert)`
  setting discovery `d` and finish `f`.

## What differs from the original workshop plan (relay to the user)
1. **Sorts taught are Bubble, Insertion, Heapsort, Merge (+ quicksort in HW)** — *not* selection
   sort. The game teaches Bubble/Insertion/Merge as core, Heapsort as a bonus.
2. **Complexity is empirical in this course** (counting + timing), not Big-O labelling. The
   complexity minigame reflects that, then adds Big-O vocabulary on top.
3. **Graphs use the pythonds-style `Vertex`/`Graph` class hierarchy with British spelling and
   the `SearchVertex`/`SearchGraph` inheritance split** — the game uses these exact names, which
   also reinforces the Week-5 inheritance material for free.
