"""Sorting concept module: the Vault minigame.

The vault's loot pile is a plain Python `list`. Sorting it turns O(n) rummaging into an
O(log n) binary-search lookup -- which is exactly why we bother.

Every sort here is ASCENDING and IN-PLACE (returns None), matching the Week 1-3 course
style. They compare elements with `<` only, so they work on numbers AND on any object
that implements __lt__ (like the game's Item -- this is the OOP <-> sorting bridge).

  bubble_sort     Week 1  -- O(n^2) worst, O(n) best (early-exit)     [CORE TODO]
  insertion_sort  Week 1  -- O(n^2) worst, O(n) best                  [CORE TODO]
  merge_sort      Week 3  -- O(n log n), divide & conquer, O(n) space [CORE TODO]
  heapsort        Week 2  -- O(n log n) via a max-heap                [BONUS TODO]
"""
from __future__ import annotations


# ======================================================================================
# Bubble sort  (Week 1)
# ======================================================================================
def bubble_sort(array: list) -> None:
    """Sort `array` ascending, in place, using bubble sort.

    Repeatedly walk the list swapping any out-of-order adjacent pair. Use a `swapped`
    flag so a already-sorted list finishes in one pass (that is the O(n) BEST case).

    Big-O target: O(n^2) worst case, O(n) best case.  Space: O(1).
    """
    # SOLUTION-START sort-bubble | swapped-flag bubble sort; shrink n to the last swap index
    n = len(array)
    swapped = True
    while swapped:
        swapped = False
        new_n = 0
        for i in range(1, n):
            if array[i] < array[i - 1]:
                array[i - 1], array[i] = array[i], array[i - 1]
                swapped = True
                new_n = i
        n = new_n
    # SOLUTION-END sort-bubble


# ======================================================================================
# Insertion sort  (Week 1)
# ======================================================================================
def insertion_sort(array: list) -> None:
    """Sort `array` ascending, in place, using insertion sort.

    For each index i from 1 upward, slide array[i] left past every larger element until
    it sits in its correct spot among the already-sorted prefix array[0..i-1].

    Big-O target: O(n^2) worst case, O(n) best case.  Space: O(1).
    """
    # SOLUTION-START sort-insertion | for i in 1..n: slide array[j] left while array[j] < array[j-1]
    n = len(array)
    for i in range(1, n):
        j = i
        while j > 0 and array[j] < array[j - 1]:
            array[j - 1], array[j] = array[j], array[j - 1]
            j -= 1
    # SOLUTION-END sort-insertion


# ======================================================================================
# Merge sort  (Week 3 -- divide & conquer)
# ======================================================================================
def merge_sort(array: list) -> None:
    """Sort `array` ascending, in place, using merge sort (divide & conquer).

    Split into left/right halves, recursively sort each, then MERGE them back into
    `array` in order. Base case: a list of length <= 1 is already sorted.

    Big-O target: O(n log n) in all cases.  Space: O(n) (the temporary halves).
    """
    # SOLUTION-START sort-merge | split at mid, recurse on halves, merge back into array
    if len(array) > 1:
        mid = len(array) // 2
        left = array[:mid]
        right = array[mid:]
        merge_sort(left)
        merge_sort(right)
        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                array[k] = left[i]
                i += 1
            else:
                array[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            array[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            array[k] = right[j]
            j += 1
            k += 1
    # SOLUTION-END sort-merge


# ======================================================================================
# Heapsort  (Week 2)  -- BONUS.  Helpers below are provided; you write heapsort().
# ======================================================================================
def left_of(index: int) -> int:
    return 2 * index + 1


def right_of(index: int) -> int:
    return (index + 1) * 2


def max_heapify(array: list, index: int, heap_size: int) -> None:
    """Sift array[index] down so the subtree rooted at index is a max-heap. (provided)"""
    while left_of(index) < heap_size:
        if right_of(index) >= heap_size:
            max_child_idx = left_of(index)
        elif array[left_of(index)] < array[right_of(index)]:
            max_child_idx = right_of(index)
        else:
            max_child_idx = left_of(index)
        if array[index] < array[max_child_idx]:
            array[index], array[max_child_idx] = array[max_child_idx], array[index]
            index = max_child_idx
        else:
            break


def build_max_heap(array: list) -> None:
    """Turn `array` into a max-heap in place. (provided)"""
    n = len(array)
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(array, i, n)


def heapsort(array: list) -> None:
    """(BONUS) Sort `array` ascending, in place, using heapsort.

    Build a max-heap, then repeatedly swap the max (index 0) to the end and re-heapify
    the shrinking front of the list. Uses the provided build_max_heap / max_heapify.

    Big-O target: O(n log n) in all cases.  Space: O(1).
    """
    # SOLUTION-START sort-heap | build_max_heap, then swap root to end and shrink+heapify
    build_max_heap(array)
    heap_end_pos = len(array) - 1
    while heap_end_pos > 0:
        array[0], array[heap_end_pos] = array[heap_end_pos], array[0]
        max_heapify(array, 0, heap_end_pos)
        heap_end_pos -= 1
    # SOLUTION-END sort-heap


# Registry the engine uses to offer sorts by name (complete).
SORTS = {
    "bubble_sort": bubble_sort,
    "insertion_sort": insertion_sort,
    "merge_sort": merge_sort,
    "heapsort": heapsort,
}
