"""Graph-traversal tests -- BFS + DFS.

Targets TODOs: bfs-search, dfs-visit.
"""
import sys

from dungeon.traversal import TraverseBFS, TraverseDFS
from dungeon.world import SearchGraph


def _graph(edges, extra_vertices=()):
    g = SearchGraph()
    for a, b in edges:
        g.add_edge(a, b)
        g.add_edge(b, a)          # undirected
    for v in extra_vertices:
        g.add_vertex(v)
    return g


DIAMOND = [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E")]


# --- BFS  [bfs-search] ----------------------------------------------------------------
def test_bfs_sets_distances():
    g = _graph(DIAMOND)
    TraverseBFS(g).search_from("A")
    dist = {v.id_: v.d for v in g}
    assert dist == {"A": 0, "B": 1, "C": 1, "D": 2, "E": 3}


def test_bfs_parent_pointers_are_one_step_closer():
    g = _graph(DIAMOND)
    TraverseBFS(g).search_from("A")
    for v in g:
        if v.id_ == "A":
            assert v.parent is None
        else:
            assert v.parent is not None
            assert v.parent.d == v.d - 1     # parent is exactly one level up


def test_bfs_shortest_path_length_and_validity():
    g = _graph(DIAMOND)
    path = TraverseBFS(g).get_shortest_path("A", "E")
    assert path is not None
    assert path[0] == "A" and path[-1] == "E"
    assert len(path) == 4                    # A -> (B|C) -> D -> E
    # every consecutive pair is adjacent
    for u, w in zip(path, path[1:]):
        assert w in g.get_neighbours_ids(u)


def test_bfs_unreachable_returns_none():
    g = _graph(DIAMOND, extra_vertices=["Z"])   # Z is isolated
    assert TraverseBFS(g).get_shortest_path("A", "Z") is None


def test_bfs_same_start_and_dest():
    g = _graph(DIAMOND)
    assert TraverseBFS(g).get_shortest_path("A", "A") == ["A"]


# --- DFS  [dfs-visit] -----------------------------------------------------------------
def test_dfs_stamps_all_discovery_and_finish_times():
    g = _graph(DIAMOND)
    TraverseDFS(g).search()
    for v in g:
        assert v.d != sys.maxsize and v.f != sys.maxsize
        assert 1 <= v.d < v.f <= 2 * g.num_vertices


def test_dfs_times_are_all_distinct_and_cover_the_range():
    g = _graph(DIAMOND)
    TraverseDFS(g).search()
    times = []
    for v in g:
        times.extend([v.d, v.f])
    assert sorted(times) == list(range(1, 2 * g.num_vertices + 1))


def test_dfs_parenthesis_nesting():
    """A child's [d, f] interval must nest strictly inside its parent's."""
    g = _graph(DIAMOND)
    TraverseDFS(g).search()
    for v in g:
        if v.parent is not None:
            assert v.parent.d < v.d
            assert v.f < v.parent.f


def test_dfs_visits_every_reachable_vertex():
    g = _graph(DIAMOND)
    TraverseDFS(g).search()
    assert all(v.colour == "black" for v in g)
