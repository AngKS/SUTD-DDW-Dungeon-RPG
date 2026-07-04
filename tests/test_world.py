"""Graph tests -- Vertex / Graph / SearchGraph.

Targets TODOs: graph-add-neighbour, graph-add-edge, graph-neighbours-ids.
Mirrors the Week-6 course API (id_, neighbours, British spelling).
"""
from dungeon import content
from dungeon.world import Graph, SearchGraph, SearchVertex, Vertex, build_dungeon


# --- Vertex.add_neighbour  [graph-add-neighbour] --------------------------------------
def test_add_neighbour_records_edge_and_weight():
    a, b = Vertex("A"), Vertex("B")
    a.add_neighbour(b, 5)
    assert b in a.get_neighbours_list()
    assert a.get_weight(b) == 5


def test_get_weight_none_when_not_adjacent():
    a, b = Vertex("A"), Vertex("B")
    assert a.get_weight(b) is None


# --- Graph.add_edge  [graph-add-edge] -------------------------------------------------
def test_add_edge_autocreates_vertices():
    g = Graph()
    g.add_edge("X", "Y", 3)
    assert "X" in g and "Y" in g
    assert g.num_vertices == 2
    assert g.get_vertex("Y") in g.get_vertex("X").get_neighbours_list()


def test_add_edge_uses_weight():
    g = Graph()
    g.add_edge("X", "Y", 7)
    assert g.get_vertex("X").get_weight(g.get_vertex("Y")) == 7


# --- Graph.get_neighbours_ids  [graph-neighbours-ids] ---------------------------------
def test_get_neighbours_ids():
    g = Graph()
    g.add_edge("A", "B")
    g.add_edge("A", "C")
    assert sorted(g.get_neighbours_ids("A")) == ["B", "C"]


def test_get_neighbours_ids_missing_room_is_empty():
    assert Graph().get_neighbours_ids("nope") == []


# --- SearchGraph inheritance (provided) -----------------------------------------------
def test_searchgraph_creates_searchvertices():
    g = SearchGraph()
    g.add_vertex("A")
    assert isinstance(g.get_vertex("A"), SearchVertex)
    assert g.get_vertex("A").colour == "white"


# --- build_dungeon integration --------------------------------------------------------
def test_build_dungeon_has_all_rooms():
    g = build_dungeon()
    assert g.num_vertices == len(content.DUNGEON_MAP)
    assert isinstance(g, SearchGraph)


def test_build_dungeon_is_undirected():
    g = build_dungeon()
    # every listed door exists in both directions
    for room, doors in content.DUNGEON_MAP.items():
        for neighbour, _cost in doors:
            assert neighbour in g.get_neighbours_ids(room)
            assert room in g.get_neighbours_ids(neighbour)


def test_build_dungeon_core_only_touches_gallery_and_cavern():
    g = build_dungeon()
    assert sorted(g.get_neighbours_ids(content.CORE)) == ["cavern", "gallery"]
