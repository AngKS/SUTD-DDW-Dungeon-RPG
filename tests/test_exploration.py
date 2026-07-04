"""Recursion tests -- count_treasure (tree recursion) + solve_relic (Towers of Hanoi).

Targets TODOs: rec-treasure, rec-hanoi.
"""
from dungeon import content
from dungeon.exploration import count_treasure, solve_relic


# --- count_treasure  [rec-treasure] ---------------------------------------------------
def test_count_treasure_single_chamber():
    assert count_treasure({"gold": 42, "chambers": []}) == 42


def test_count_treasure_one_level():
    chamber = {"gold": 10, "chambers": [
        {"gold": 5, "chambers": []},
        {"gold": 7, "chambers": []},
    ]}
    assert count_treasure(chamber) == 22


def test_count_treasure_deeply_nested():
    chamber = {"gold": 1, "chambers": [
        {"gold": 2, "chambers": [
            {"gold": 4, "chambers": [{"gold": 8, "chambers": []}]},
        ]},
    ]}
    assert count_treasure(chamber) == 15


def test_count_treasure_matches_game_content():
    assert count_treasure(content.TREASURE_CHAMBERS) == 140


# --- solve_relic (Towers of Hanoi)  [rec-hanoi] ---------------------------------------
def test_relic_one_ring():
    assert solve_relic(1, "A", "C", "B") == ["Move ring 1 from A to C."]


def test_relic_two_rings():
    assert solve_relic(2, "A", "C", "B") == [
        "Move ring 1 from A to B.",
        "Move ring 2 from A to C.",
        "Move ring 1 from B to C.",
    ]


def test_relic_move_count_is_2_pow_n_minus_1():
    for n in range(1, 8):
        assert len(solve_relic(n, "A", "C", "B")) == 2 ** n - 1


def test_relic_three_rings_exact_sequence():
    assert solve_relic(3, "A", "C", "B") == [
        "Move ring 1 from A to C.",
        "Move ring 2 from A to B.",
        "Move ring 1 from C to B.",
        "Move ring 3 from A to C.",
        "Move ring 1 from B to A.",
        "Move ring 2 from B to C.",
        "Move ring 1 from A to C.",
    ]
