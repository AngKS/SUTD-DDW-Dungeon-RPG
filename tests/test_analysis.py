"""Complexity tests -- empirical classification + formal (limit-based) relations.

Targets TODOs: bigo-classify, bigo-relation.
Also checks the Probe comparison-counter and the Oracle quiz helper (provided).
"""
import math

from dungeon import content
from dungeon.analysis import (asymptotic_relation, classify_complexity, is_correct,
                              measure_comparisons, measure_growth)
from dungeon.inventory import bubble_sort, insertion_sort, merge_sort

SIZES = [10, 20, 40, 80, 160]


# --- classify_complexity  [bigo-classify] ---------------------------------------------
def test_classify_constant():
    assert classify_complexity(SIZES, [5, 5, 5, 5, 5]) == "O(1)"


def test_classify_logarithmic():
    counts = [round(100 * math.log2(n)) for n in SIZES]
    assert classify_complexity(SIZES, counts) == "O(log n)"


def test_classify_linear():
    assert classify_complexity(SIZES, list(SIZES)) == "O(n)"


def test_classify_linearithmic():
    counts = [round(n * math.log2(n)) for n in SIZES]
    assert classify_complexity(SIZES, counts) == "O(n log n)"


def test_classify_quadratic():
    assert classify_complexity(SIZES, [n * n for n in SIZES]) == "O(n^2)"


# --- classify on REAL measured sort growth (integration) ------------------------------
def test_quadratic_sorts_measure_as_quadratic():
    for sort_fn in (bubble_sort, insertion_sort):
        sizes, counts = measure_growth(sort_fn)
        assert classify_complexity(sizes, counts) == "O(n^2)"


def test_merge_sort_measures_as_linearithmic():
    sizes, counts = measure_growth(merge_sort)
    assert classify_complexity(sizes, counts) == "O(n log n)"


# --- asymptotic_relation (limit-based o / Theta / omega)  [bigo-relation] --------------
def _vals(fn):
    return [fn(n) for n in SIZES]


def test_relation_little_o():
    # n vs n^2 : ratio -> 0
    assert asymptotic_relation(_vals(lambda n: n), _vals(lambda n: n * n)) == "o"


def test_relation_theta_constant_factor():
    # 3n^2 vs n^2 : ratio -> 3 (a positive constant)
    assert asymptotic_relation(_vals(lambda n: 3 * n * n), _vals(lambda n: n * n)) == "Theta"


def test_relation_little_omega():
    # n^2 vs n : ratio -> infinity
    assert asymptotic_relation(_vals(lambda n: n * n), _vals(lambda n: n)) == "omega"


def test_relation_cubic_over_quadratic_is_omega():
    assert asymptotic_relation(_vals(lambda n: n ** 3), _vals(lambda n: n * n)) == "omega"


def test_relation_linear_over_cubic_is_o():
    assert asymptotic_relation(_vals(lambda n: n), _vals(lambda n: n ** 3)) == "o"


# --- Probe comparison counter + quiz helper (provided) --------------------------------
def test_measure_comparisons_positive_and_growing():
    small = measure_comparisons(bubble_sort, 10)
    big = measure_comparisons(bubble_sort, 80)
    assert small > 0 and big > small


def test_is_correct_is_case_insensitive():
    q = content.BIGO_QUESTIONS[0]
    assert is_correct(q, q["answer"].upper())
    assert not is_correct(q, "definitely wrong")


def test_every_quiz_answer_is_one_of_its_options():
    for q in content.BIGO_QUESTIONS:
        assert q["answer"] in q["options"]
