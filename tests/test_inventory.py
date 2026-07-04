"""Sorting tests -- bubble / insertion / merge / heap.

Targets TODOs: sort-bubble, sort-insertion, sort-merge, sort-heap.
Each sort must be ASCENDING, IN PLACE (returns None), and work on numbers AND on any
object with __lt__ (Items) -- the OOP <-> sorting bridge.
"""
import random

import pytest

from dungeon.entities import Item
from dungeon.inventory import bubble_sort, heapsort, insertion_sort, merge_sort

SORTS = [bubble_sort, insertion_sort, merge_sort, heapsort]

CASES = [
    [],
    [1],
    [2, 1],
    [5, 3, 8, 1, 9, 2, 7],
    [1, 2, 3, 4, 5],            # already sorted
    [5, 4, 3, 2, 1],            # reverse
    [3, 1, 3, 2, 1, 3],         # duplicates
    [7, 7, 7, 7],               # all equal
]


@pytest.mark.parametrize("sort_fn", SORTS, ids=[f.__name__ for f in SORTS])
@pytest.mark.parametrize("data", CASES, ids=[str(c) for c in CASES])
def test_sorts_numbers(sort_fn, data):
    arr = list(data)
    result = sort_fn(arr)
    assert result is None, f"{sort_fn.__name__} must sort IN PLACE and return None"
    assert arr == sorted(data)


@pytest.mark.parametrize("sort_fn", SORTS, ids=[f.__name__ for f in SORTS])
def test_sorts_are_correct_on_random_input(sort_fn):
    random.seed(1)
    arr = random.sample(range(1000), 200)
    expected = sorted(arr)
    sort_fn(arr)
    assert arr == expected


@pytest.mark.parametrize("sort_fn", SORTS, ids=[f.__name__ for f in SORTS])
def test_sorts_items_via_lt(sort_fn):
    """Sorting a list of Item objects must use Item.__lt__ (value order)."""
    items = [Item("ruby", 88), Item("spoon", 1), Item("bar", 64), Item("coin", 3)]
    sort_fn(items)
    assert [it.value for it in items] == [1, 3, 64, 88]
