"""Graph-traversal concept module: navigating the dungeon.

Week-6 traversals over the SearchGraph:
  * BFS (iterative, list-backed Queue) -- finds the SHORTEST path (fewest doors) to a
    room; used by "auto-travel" and to locate the exit / the Core.
  * DFS (recursive dfs_visit) -- fully EXPLORES the dungeon, stamping discovery/finish
    times; used by "map the whole dungeon".

Colours: "white" = unseen, "grey" = discovered/frontier, "black" = finished.
TODOs: TraverseBFS.search_from and TraverseDFS.dfs_visit.
"""
from __future__ import annotations

import sys
from typing import Any, Optional

from .world import SearchGraph, SearchVertex


# ======================================================================================
# Queue  (the list-backed FIFO the course uses for BFS -- provided)
# ======================================================================================
class Queue:
    def __init__(self) -> None:
        self._items: list[Any] = []

    def enqueue(self, item: Any) -> None:
        self._items.append(item)

    def dequeue(self) -> Any:
        return self._items.pop(0)

    def peek(self) -> Any:
        return self._items[0] if self._items else None

    @property
    def is_empty(self) -> bool:
        return len(self._items) == 0

    @property
    def size(self) -> int:
        return len(self._items)


# ======================================================================================
# TraverseGraph base (provided)
# ======================================================================================
class TraverseGraph:
    def __init__(self, g: SearchGraph) -> None:
        self.graph: SearchGraph = g

    def clear_vertices(self) -> None:
        for vertex in self.graph:
            vertex.colour = "white"
            vertex.d = sys.maxsize
            vertex.f = sys.maxsize
            vertex.parent = None

    def __iter__(self):
        return iter(list(self.graph))

    def __len__(self) -> int:
        return self.graph.num_vertices


# ======================================================================================
# BFS
# ======================================================================================
class TraverseBFS(TraverseGraph):
    def search_from(self, start: str) -> None:
        """Breadth-first search from room `start`.

        Reset every room to white with no parent, then explore outward level by level
        using a Queue. For each room you reach for the first time (a white neighbour):
        colour it grey, set its distance `d` to the current room's d + 1, set its
        `parent` to the current room, and enqueue it. Colour a room black once you have
        finished scanning its neighbours.

        After this runs, each reachable room's `d` is its shortest distance (in doors)
        from `start`, and `parent` pointers trace the shortest path back.
        Big-O target: O(V + E).  Concept: BFS (Week 6).
        """
        # SOLUTION-START bfs-search | reset white; grey start (d=0); queue loop colouring neighbours
        start_vertex = self.graph.get_vertex(start)
        if start_vertex is None:
            return
        for vertex in self.graph:
            vertex.colour = "white"
            vertex.d = sys.maxsize
            vertex.parent = None
        start_vertex.colour = "grey"
        start_vertex.d = 0
        start_vertex.parent = None
        q = Queue()
        q.enqueue(start_vertex)
        while not q.is_empty:
            current = q.dequeue()
            for neighbour in current.get_neighbours_list():
                if neighbour.colour == "white":
                    neighbour.colour = "grey"
                    neighbour.d = current.d + 1
                    neighbour.parent = current
                    q.enqueue(neighbour)
            current.colour = "black"
        # SOLUTION-END bfs-search

    def get_shortest_path(self, start: str, dest: str) -> Optional[list[str]]:
        """Shortest room-path from `start` to `dest` as a list of room ids, or None if
        `dest` is unreachable. Runs search_from then walks parent pointers (provided)."""
        self.search_from(start)
        start_vertex = self.graph.get_vertex(start)
        dest_vertex = self.graph.get_vertex(dest)
        if start_vertex is None or dest_vertex is None:
            return None
        if start == dest:
            return [start]
        if dest_vertex.parent is None:
            return None  # unreachable
        result: list[str] = []
        self._trace(dest_vertex, result)
        return result

    def _trace(self, vertex: SearchVertex, result: list[str]) -> None:
        """Recursively append ids from the start down to `vertex` (provided)."""
        if vertex.parent is not None:
            self._trace(vertex.parent, result)
        result.append(vertex.id_)


# ======================================================================================
# DFS
# ======================================================================================
class TraverseDFS(TraverseGraph):
    def __init__(self, g: SearchGraph) -> None:
        super().__init__(g)
        self.time: int = 0

    def search(self) -> None:
        """Full DFS over the whole graph: reset, then dfs_visit each still-white room
        (provided)."""
        for vertex in self.graph:
            vertex.colour = "white"
            vertex.parent = None
        self.time = 0
        for vertex in self.graph:
            if vertex.colour == "white":
                self.dfs_visit(vertex)

    def dfs_visit(self, vertex: SearchVertex) -> None:
        """Recursively depth-first visit `vertex`.

        Steps (this is the classic recursive DFS-VISIT):
          1. advance self.time by 1 and record it as this room's discovery time `d`,
          2. colour this room grey,
          3. for each WHITE neighbour: set its parent to this room and dfs_visit it,
          4. colour this room black,
          5. advance self.time by 1 and record it as this room's finish time `f`.

        Big-O target: O(V + E) across the whole search.  Concept: recursive DFS (Week 6).
        """
        # SOLUTION-START dfs-visit | time++ d, grey, recurse white neighbours (set parent), black, time++ f
        self.time += 1
        vertex.d = self.time
        vertex.colour = "grey"
        for neighbour in vertex.get_neighbours_list():
            if neighbour.colour == "white":
                neighbour.parent = vertex
                self.dfs_visit(neighbour)
        vertex.colour = "black"
        self.time += 1
        vertex.f = self.time
        # SOLUTION-END dfs-visit


# ======================================================================================
# Convenience wrappers the engine uses (complete)
# ======================================================================================
def shortest_path(graph: SearchGraph, start: str, dest: str) -> Optional[list[str]]:
    return TraverseBFS(graph).get_shortest_path(start, dest)


def discovery_order(graph: SearchGraph, start: str) -> list[str]:
    """Room ids in the order DFS first discovers them, starting at `start`."""
    dfs = TraverseDFS(graph)
    for vertex in graph:
        vertex.colour = "white"
        vertex.parent = None
    dfs.time = 0
    start_vertex = graph.get_vertex(start)
    order: list[str] = []
    if start_vertex is None:
        return order

    # a tiny local DFS that records discovery order (uses the participant's dfs_visit
    # indirectly would change f/d; here we just want the order for flavour text)
    seen: set[str] = set()

    def visit(v: SearchVertex) -> None:
        seen.add(v.id_)
        order.append(v.id_)
        for nb in v.get_neighbours_list():
            if nb.id_ not in seen:
                visit(nb)

    visit(start_vertex)
    return order
