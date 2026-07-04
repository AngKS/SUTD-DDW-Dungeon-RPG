"""Dungeon DATA — the reskinnable content layer (no CS logic).

Everything here is plain data. The engine builds the OOP objects and the graph from
these tables, so a new theme only needs to edit this file + art.py.

The DUNGEON_MAP is an adjacency list of rooms. Rooms are graph VERTICES; the doors
between them are EDGES with a travel "cost" (weight). This is the exact structure the
Week-6 `Graph` class stores.
"""
from __future__ import annotations

# --- the dungeon graph ----------------------------------------------------------------
# room id -> list of (neighbour_room_id, cost) doors. Undirected: build_dungeon() adds
# both directions. Room "A" is the entrance; room "core" holds the Order-Dragon.
DUNGEON_MAP: dict[str, list[tuple[str, int]]] = {
    "entrance": [("hall", 1), ("crypt", 1)],
    "hall":     [("entrance", 1), ("vault", 1), ("armoury", 1)],
    "crypt":    [("entrance", 1), ("armoury", 1), ("well", 1)],
    "armoury":  [("hall", 1), ("crypt", 1), ("gallery", 1)],
    "vault":    [("hall", 1), ("gallery", 1)],
    "well":     [("crypt", 1), ("cavern", 1)],
    # gallery<->cavern is a direct door so the Core is never a travel shortcut between
    # them -- the boss room is only ever entered on purpose.
    "gallery":  [("vault", 1), ("armoury", 1), ("cavern", 1), ("core", 1)],
    "cavern":   [("well", 1), ("gallery", 1), ("core", 1)],
    "core":     [("gallery", 1), ("cavern", 1)],
}

ENTRANCE = "entrance"
CORE = "core"

# Human-facing room descriptions (cosmetic).
ROOM_INFO: dict[str, dict[str, str]] = {
    "entrance": {"name": "The Entrance",       "desc": "A cracked archway. Torchlight gutters."},
    "hall":     {"name": "The Grand Hall",     "desc": "Broken columns march into the dark."},
    "crypt":    {"name": "The Crypt",          "desc": "Bones. So many bones."},
    "armoury":  {"name": "The Armoury",        "desc": "Rusted racks; a few blades survive."},
    "vault":    {"name": "The Vault",          "desc": "Coins strewn everywhere, utterly unsorted."},
    "well":     {"name": "The Bottomless Well", "desc": "A cold draft rises from below."},
    "gallery":  {"name": "The Gallery",        "desc": "Statues of forgotten sorters watch you."},
    "cavern":   {"name": "The Echoing Cavern",  "desc": "Every footstep returns... eventually."},
    "core":     {"name": "The Core",           "desc": "The Order-Dragon coils around a pulsing crystal."},
}

# Which enemy (by key into ENEMY_STATS) waits in each room. None => empty room.
ROOM_ENEMY: dict[str, str | None] = {
    "entrance": None,
    "hall":     "goblin",
    "crypt":    "skeleton",
    "armoury":  "rat",
    "vault":    None,        # the vault is the sorting minigame, not a fight
    "well":     "slime",
    "gallery":  "goblin",
    "cavern":   "skeleton",
    "core":     "dragon",
}

# --- enemies (data for the OOP Enemy classes) -----------------------------------------
# threat is the sort key used by the vault/bestiary sorting minigame.
ENEMY_STATS: dict[str, dict] = {
    "rat":      {"name": "Cave Rat",      "hp": 8,   "attack": 3,  "xp": 4,   "threat": 1,  "kind": "Enemy"},
    "goblin":   {"name": "Goblin",        "hp": 14,  "attack": 5,  "xp": 8,   "threat": 3,  "kind": "Goblin"},
    "skeleton": {"name": "Skeleton",      "hp": 18,  "attack": 6,  "xp": 12,  "threat": 5,  "kind": "Enemy"},
    "slime":    {"name": "Green Slime",   "hp": 20,  "attack": 4,  "xp": 10,  "threat": 4,  "kind": "Slime"},
    "dragon":   {"name": "Order-Dragon",  "hp": 60,  "attack": 12, "xp": 100, "threat": 99, "kind": "Dragon"},
}

# --- items (data for the OOP Item classes) --------------------------------------------
# The vault's loot pile. Sorted by `value` in the sorting minigame (via Item.__lt__).
LOOT_PILE: list[dict] = [
    {"name": "Copper Coin",     "value": 3,   "kind": "Item"},
    {"name": "Silver Chalice",  "value": 47,  "kind": "Item"},
    {"name": "Iron Dagger",     "value": 12,  "kind": "Weapon", "damage": 4},
    {"name": "Ruby",            "value": 88,  "kind": "Item"},
    {"name": "Health Potion",   "value": 25,  "kind": "Potion", "heal": 20},
    {"name": "Gold Bar",        "value": 64,  "kind": "Item"},
    {"name": "Bent Spoon",      "value": 1,   "kind": "Item"},
    {"name": "Flame Sword",     "value": 75,  "kind": "Weapon", "damage": 9},
    {"name": "Jade Amulet",     "value": 39,  "kind": "Item"},
    {"name": "Cracked Shield",  "value": 18,  "kind": "Item"},
]

# The hero's starting kit.
HERO_START = {"name": "Ordered One", "hp": 45, "attack": 8}
STARTER_WEAPON = {"name": "Worn Shortsword", "value": 10, "kind": "Weapon", "damage": 5}
STARTER_POTION = {"name": "Health Potion", "value": 25, "kind": "Potion", "heal": 22}

# --- recursion minigame data ---------------------------------------------------------
# Nested treasure chambers for count_treasure() (tree recursion). Total gold = 140.
TREASURE_CHAMBERS: dict = {
    "gold": 12,
    "chambers": [
        {"gold": 30, "chambers": [
            {"gold": 5, "chambers": []},
            {"gold": 8, "chambers": [{"gold": 20, "chambers": []}]},
        ]},
        {"gold": 15, "chambers": []},
        {"gold": 3, "chambers": [
            {"gold": 7, "chambers": []},
            {"gold": 40, "chambers": []},
        ]},
    ],
}

# Number of rings on the ancient relic (Towers of Hanoi puzzle). 3 rings -> 7 moves.
RELIC_RINGS: int = 3

# --- complexity minigame: the ORACLE OF GROWTH ---------------------------------------
# The course (Week "Analysing Computation Time") defines asymptotic notation with LIMITS:
#     f = O(g)      <=>  lim sup f/g < infinity          (upper bound,   like <=)
#     f = o(g)      <=>  lim f/g = 0                      (strict upper,  like <)
#     f = Theta(g)  <=>  f = O(g) AND g = O(f)            (tight bound,   like =)
#     f = Omega(g)  <=>  exists c,x0: f >= c*g for x>=x0  (lower bound,   like >=)
#     f = omega(g)  <=>  lim g/f = 0                      (strict lower,  like >)
# The Oracle drills these definitions, the limit calculations, best/worst case, and space.
# Each question: `prompt` (+ optional `code`), `options`, `answer`, `why`, `category`.
BIGO_QUESTIONS: list[dict] = [
    # --- category: notation meaning (limit-based definitions) -------------------------
    {
        "category": "definition",
        "prompt": "By the course definition, f(n) = o(g(n)) (little-o) means the ratio f/g...",
        "options": ["tends to 0", "tends to a positive constant", "tends to infinity"],
        "answer": "tends to 0",
        "why": "little-o is the STRICT upper bound: lim f/g = 0. f is dwarfed by g. (like f < g)",
    },
    {
        "category": "definition",
        "prompt": "f(n) = Theta(g(n)) holds exactly when...",
        "options": ["f = O(g) and g = O(f)", "lim f/g = 0", "f = O(g) only"],
        "answer": "f = O(g) and g = O(f)",
        "why": "Theta is the TIGHT bound: g bounds f from above AND f bounds g from above. (like f = g)",
    },
    {
        "category": "definition",
        "prompt": "Big-O (O) behaves like which comparison between growth rates?",
        "options": ["<=  (at most)", "=  (exactly)", ">=  (at least)"],
        "answer": "<=  (at most)",
        "why": "O is an UPPER bound: lim sup f/g < infinity. Omega is >=, Theta is =, o is <, omega is >.",
    },
    {
        "category": "definition",
        "prompt": "Omega(g) (big-Omega) is defined as: exists c, x0 such that for x >= x0 ...",
        "options": ["f(x) >= c*|g(x)|", "f(x) <= c*|g(x)|", "f(x) = c*|g(x)|"],
        "answer": "f(x) >= c*|g(x)|",
        "why": "Omega is the LOWER bound. Note f = O(g) iff g = Omega(f) -- the course's symmetry rule.",
    },
    # --- category: limit calculation --------------------------------------------------
    {
        "category": "limit",
        "prompt": "lim (x^2 + 100x + 10) / x^2  as x -> infinity  =  1. The TIGHTEST bound is:",
        "options": ["Theta(x^2)", "o(x^2)", "omega(x^2)"],
        "answer": "Theta(x^2)",
        "why": "Ratio -> a positive constant (1) => f is Theta(x^2). (It is also O(x^2), the course's example.)",
    },
    {
        "category": "limit",
        "prompt": "lim (n) / (n^2) as n -> infinity = 0. Therefore n is ___ of n^2:",
        "options": ["o(n^2)  (strict upper)", "Theta(n^2)  (tight)", "omega(n^2)  (strict lower)"],
        "answer": "o(n^2)  (strict upper)",
        "why": "Ratio -> 0 => little-o. Linear is strictly below quadratic.",
    },
    {
        "category": "limit",
        "prompt": "lim (n^2) / (n log n) as n -> infinity = infinity. Therefore n^2 is ___ of n log n:",
        "options": ["omega(n log n)  (strict lower)", "o(n log n)  (strict upper)", "Theta(n log n)"],
        "answer": "omega(n log n)  (strict lower)",
        "why": "Ratio -> infinity => little-omega. n^2 grows strictly faster than n log n.",
    },
    # --- category: code -> Theta class ------------------------------------------------
    {
        "category": "code",
        "prompt": "What is the time complexity of this function?",
        "code": ["def first(items):", "    return items[0]"],
        "options": ["Theta(1)", "Theta(n)", "Theta(n^2)"],
        "answer": "Theta(1)",
        "why": "One indexing op. Cost does not grow with n -> constant time.",
    },
    {
        "category": "code",
        "prompt": "What is the time complexity of this function?",
        "code": ["def total(items):", "    s = 0", "    for x in items:   # n times", "        s += x", "    return s"],
        "options": ["Theta(1)", "Theta(n)", "Theta(n^2)"],
        "answer": "Theta(n)",
        "why": "A single loop over n items -> linear time.",
    },
    {
        "category": "code",
        "prompt": "What is the time complexity of this function?",
        "code": ["def has_dup(items):", "    for i in items:       # n times",
                 "        for j in items:   # n times each", "            if i is not j and i == j:",
                 "                return True", "    return False"],
        "options": ["Theta(n)", "Theta(n log n)", "Theta(n^2)"],
        "answer": "Theta(n^2)",
        "why": "Loop inside a loop, each over n -> n*n comparisons. This is bubble sort's shape.",
    },
    {
        "category": "code",
        "prompt": "What is the time complexity of this search on a SORTED list?",
        "code": ["def bsearch(a, target):", "    lo, hi = 0, len(a) - 1", "    while lo <= hi:   # halves each step",
                 "        mid = (lo + hi) // 2", "        if a[mid] == target: return mid",
                 "        if a[mid] < target: lo = mid + 1", "        else: hi = mid - 1", "    return -1"],
        "options": ["Theta(log n)", "Theta(n)", "Theta(n^2)"],
        "answer": "Theta(log n)",
        "why": "Each step discards half the items -> logarithmic. THIS is why we sort the vault.",
    },
    # --- category: best / worst case --------------------------------------------------
    {
        "category": "case",
        "prompt": "Bubble sort (with early-exit) on an ALREADY-SORTED list is:",
        "options": ["O(n)  best case", "O(n^2)  worst case", "O(n log n)"],
        "answer": "O(n)  best case",
        "why": "One clean pass with no swaps -> early exit -> O(n). The course's best-case (sorted) column.",
    },
    {
        "category": "case",
        "prompt": "Bubble sort or insertion sort on a RANDOM (reverse) list is:",
        "options": ["O(n^2)  worst case", "O(n)  best case", "O(n log n)"],
        "answer": "O(n^2)  worst case",
        "why": "Every element bubbles past every other -> ~n(n-1)/2 comparisons -> quadratic.",
    },
    {
        "category": "case",
        "prompt": "Heapsort's complexity on ANY input (best or worst) is:",
        "options": ["O(n log n)", "O(n^2)", "O(n)"],
        "answer": "O(n log n)",
        "why": "n removals, each an O(log n) heapify. Same in best and worst case -- no bad inputs.",
    },
    # --- category: space complexity ---------------------------------------------------
    {
        "category": "space",
        "prompt": "Bubble/insertion sort rearrange the list IN PLACE. Their extra (auxiliary) SPACE is:",
        "options": ["O(1)", "O(n)", "O(n log n)"],
        "answer": "O(1)",
        "why": "Only a couple of temp variables regardless of n -> constant auxiliary space.",
    },
    {
        "category": "space",
        "prompt": "Merge sort copies elements into temporary left/right arrays. Its auxiliary SPACE is:",
        "options": ["O(n)", "O(1)", "O(log n)"],
        "answer": "O(n)",
        "why": "The temporary arrays hold up to n elements. Faster time (n log n) but costs O(n) space.",
    },
]

# Known complexity of each sort (course's table). Used by the vault's post-sort readout.
SORT_COMPLEXITY: dict[str, dict[str, str]] = {
    "bubble_sort":    {"best": "O(n)",       "worst": "O(n^2)",     "space": "O(1)"},
    "insertion_sort": {"best": "O(n)",       "worst": "O(n^2)",     "space": "O(1)"},
    "merge_sort":     {"best": "O(n log n)", "worst": "O(n log n)", "space": "O(n)"},
    "heapsort":       {"best": "O(n log n)", "worst": "O(n log n)", "space": "O(1)"},
}

# Input sizes used by the empirical growth minigame (classify_complexity / the readout).
GROWTH_SIZES: list[int] = [10, 20, 40, 80, 160]
