"""Graph concept module: the dungeon map IS a graph.

Rooms are VERTICES; the doors between them are EDGES (with a travel cost / weight). This
is the exact Week-6 course design -- the pythonds-style Vertex / Graph hierarchy, with the
SearchVertex / SearchGraph split that also reinforces Week-5 inheritance:

    Vertex        id_, neighbours{Vertex: weight}; add_neighbour / get_neighbours_list
     +-- SearchVertex   adds colour / d / f / parent (for BFS & DFS)

    Graph         vertices{id: Vertex}; add_vertex / add_edge / get_neighbours_ids
     +-- SearchGraph    overrides _create_vertex() to make SearchVertex objects

British spelling (colour, neighbour) matches the course. TODOs are marked below.
"""
from __future__ import annotations

import sys
from typing import Iterator, Optional

from . import content

Number = int | float


# ======================================================================================
# Vertex
# ======================================================================================
class Vertex:
    """A single room. Its `neighbours` dict maps each adjacent Vertex to the edge weight."""

    def __init__(self, id_: str = "") -> None:
        self.id_: str = id_
        self.neighbours: dict[Vertex, Number] = {}

    @property
    def id(self) -> str:
        return self.id_

    def add_neighbour(self, neighbour_vertex: "Vertex", weight: Number = 1) -> None:
        """Record `neighbour_vertex` as adjacent to this vertex, with edge cost `weight`.

        `self.neighbours` maps a neighbouring Vertex object -> its edge weight.
        Big-O target: O(1).  Concept: adjacency-list construction (Week 6).
        """
        # SOLUTION-START graph-add-neighbour | self.neighbours[neighbour_vertex] = weight
        self.neighbours[neighbour_vertex] = weight
        # SOLUTION-END graph-add-neighbour

    def get_neighbours_list(self) -> list["Vertex"]:
        """The adjacent Vertex objects (provided)."""
        return list(self.neighbours.keys())

    def get_weight(self, neighbour_vertex: "Vertex") -> Optional[Number]:
        """The weight of the edge to `neighbour_vertex`, or None if not adjacent (provided)."""
        return self.neighbours.get(neighbour_vertex)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vertex):
            return NotImplemented
        return self.id_ == other.id_

    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Vertex):
            return NotImplemented
        return self.id_ < other.id_

    def __hash__(self) -> int:
        return hash(self.id_)

    def __str__(self) -> str:
        names = ", ".join(v.id_ for v in self.neighbours)
        return f"Vertex {self.id_} -> [{names}]"


# ======================================================================================
# Graph
# ======================================================================================
class Graph:
    """A collection of vertices keyed by id. Undirected edges are added in both directions
    by build_dungeon()."""

    def __init__(self) -> None:
        self.vertices: dict[str, Vertex] = {}

    def _create_vertex(self, id_: str) -> Vertex:
        """Factory for a new vertex. Subclasses override this (see SearchGraph)."""
        return Vertex(id_)

    def add_vertex(self, id_: str) -> Vertex:
        """Create the vertex `id_` if new, and return it (provided)."""
        if id_ not in self.vertices:
            self.vertices[id_] = self._create_vertex(id_)
        return self.vertices[id_]

    def get_vertex(self, id_: str) -> Optional[Vertex]:
        """The Vertex for `id_`, or None if there is no such room (provided)."""
        return self.vertices.get(id_)

    def add_edge(self, start_v: str, end_v: str, weight: Number = 1) -> None:
        """Add a door from room `start_v` to room `end_v` with travel cost `weight`.

        Make sure BOTH rooms exist first (create any that are missing with add_vertex),
        then register `end_v` as a neighbour of `start_v` (use the Vertex.add_neighbour
        you implemented above).
        Big-O target: O(1).  Concept: graph construction (Week 6).
        """
        # SOLUTION-START graph-add-edge | ensure both vertices exist, then start.add_neighbour(end, weight)
        if start_v not in self.vertices:
            self.add_vertex(start_v)
        if end_v not in self.vertices:
            self.add_vertex(end_v)
        self.vertices[start_v].add_neighbour(self.vertices[end_v], weight)
        # SOLUTION-END graph-add-edge

    def get_neighbours_ids(self, id_: str) -> list[str]:
        """Return the ids of the rooms adjacent to room `id_`.

        Return an empty list if the room does not exist. Otherwise look up the vertex and
        collect the id of each of its neighbours.
        Big-O target: O(deg) in the number of neighbours.  Concept: adjacency query (Week 6).
        """
        # SOLUTION-START graph-neighbours-ids | get_vertex; [] if None; else the id of each neighbour
        vertex = self.get_vertex(id_)
        if vertex is None:
            return []
        return [n.id_ for n in vertex.get_neighbours_list()]
        # SOLUTION-END graph-neighbours-ids

    def __contains__(self, id_: str) -> bool:
        return id_ in self.vertices

    def __iter__(self) -> Iterator[Vertex]:
        for v in self.vertices.values():
            yield v

    @property
    def num_vertices(self) -> int:
        return len(self.vertices)


# ======================================================================================
# SearchVertex / SearchGraph  (inheritance -- Week 5/6)  -- provided
# ======================================================================================
class SearchVertex(Vertex):
    """A Vertex decorated with the bookkeeping BFS/DFS need: colour, distance/discovery
    time (d), finish time (f), and parent pointer."""

    def __init__(self, id_: str = "") -> None:
        super().__init__(id_)
        self._colour: str = "white"
        self._d: int = sys.maxsize
        self._f: int = sys.maxsize
        self._parent: Optional[SearchVertex] = None

    @property
    def colour(self) -> str:
        return self._colour

    @colour.setter
    def colour(self, value: str) -> None:
        self._colour = value

    @property
    def d(self) -> int:
        return self._d

    @d.setter
    def d(self, value: int) -> None:
        self._d = value

    @property
    def f(self) -> int:
        return self._f

    @f.setter
    def f(self, value: int) -> None:
        self._f = value

    @property
    def parent(self) -> Optional["SearchVertex"]:
        return self._parent

    @parent.setter
    def parent(self, value: Optional["SearchVertex"]) -> None:
        self._parent = value


class SearchGraph(Graph):
    """A Graph whose vertices are SearchVertex objects (inheritance: only the factory
    changes)."""

    def _create_vertex(self, id_: str) -> SearchVertex:
        return SearchVertex(id_)


# ======================================================================================
# Build the dungeon map from content data (complete)
# ======================================================================================
def build_dungeon() -> SearchGraph:
    """Construct the dungeon as a SearchGraph from content.DUNGEON_MAP.

    The map lists each door in both directions, so adding a directed edge per listing
    yields an undirected graph. Relies on the add_vertex / add_edge / add_neighbour
    methods above -- so it only works once those TODOs are implemented.
    """
    g = SearchGraph()
    for room, doors in content.DUNGEON_MAP.items():
        g.add_vertex(room)
        for neighbour, cost in doors:
            g.add_edge(room, neighbour, cost)
    return g
