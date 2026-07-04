"""Complexity concept module: the Oracle of Growth + empirical measurement.

This module drills the course's "Analysing Computation Time" material -- the formal
asymptotic notation defined with LIMITS:

    f = O(g)      <=>  lim sup f/g < infinity        upper bound   (like <=)
    f = o(g)      <=>  lim f/g = 0                    strict upper  (like <)
    f = Theta(g)  <=>  f = O(g) and g = O(f)          tight bound   (like =)
    f = Omega(g)  <=>  exists c,x0: f >= c|g|          lower bound   (like >=)
    f = omega(g)  <=>  lim g/f = 0                     strict lower  (like >)

Two ways to reason about cost, both taught in the course:
  * EMPIRICAL  -- count operations at growing n and watch the growth  (classify_complexity)
  * FORMAL     -- inspect the limit of the ratio f/g                   (asymptotic_relation)

The Probe class lets the game MEASURE how many comparisons a sort really performs, so the
vault can show real numbers behind the Big-O label.
"""
from __future__ import annotations

from typing import Callable

from . import content

# ======================================================================================
# Comparison counting  (empirical measurement -- provided)
# ======================================================================================
_comparisons: int = 0


class Probe:
    """A comparable wrapper that counts every `<` comparison made against it.

    Sort a list of Probes and read `comparison_count()` to learn exactly how many
    comparisons the algorithm performed -- the operation-counting the course teaches.
    """

    __slots__ = ("value",)

    def __init__(self, value: int) -> None:
        self.value = value

    def __lt__(self, other: "Probe") -> bool:
        global _comparisons
        _comparisons += 1
        return self.value < other.value


def reset_counter() -> None:
    global _comparisons
    _comparisons = 0


def comparison_count() -> int:
    return _comparisons


def _shuffled_probes(n: int, seed: int) -> list[Probe]:
    """A deterministic shuffled list of n Probes (course-style: seed then shuffle)."""
    import random

    values = list(range(n))
    random.seed(seed)
    random.shuffle(values)
    return [Probe(v) for v in values]


def measure_comparisons(sort_fn: Callable[[list], None], n: int, seed: int = 42) -> int:
    """Run `sort_fn` on n shuffled Probes and return the number of `<` comparisons."""
    data = _shuffled_probes(n, seed)
    reset_counter()
    sort_fn(data)
    return comparison_count()


def measure_growth(sort_fn: Callable[[list], None],
                   sizes: list[int] | None = None) -> tuple[list[int], list[int]]:
    """Measure `sort_fn`'s comparison count across a range of input sizes.

    Returns (sizes, counts). Feeds straight into classify_complexity(). (provided)
    """
    if sizes is None:
        sizes = content.GROWTH_SIZES
    counts = [measure_comparisons(sort_fn, n) for n in sizes]
    return sizes, counts


# ======================================================================================
# classify_complexity  --  EMPIRICAL growth classification              [CORE TODO]
# ======================================================================================
def classify_complexity(sizes: list[int], counts: list[int]) -> str:
    """Given operation `counts` measured at successively DOUBLING input `sizes`, name the
    growth class as one of: "O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)".

    The idea the course teaches: watch what happens to the work when n DOUBLES.
        * O(1)      -- work barely changes            (ratio ~ 1)
        * O(log n)  -- work grows by a constant add   (ratio ~ 1.2)
        * O(n)      -- work doubles                    (ratio ~ 2)
        * O(n log n)-- work slightly more than doubles (ratio ~ 2.3)
        * O(n^2)    -- work quadruples                 (ratio ~ 4)

    Compute the average ratio of consecutive counts (counts[i] / counts[i-1]) and bucket
    it. Assume each size is about double the previous (the game uses [10,20,40,80,160]).

    Big-O target: O(k) in the number of samples.  Concept: empirical analysis (Week 2).
    """
    # SOLUTION-START bigo-classify | average consecutive ratio, then bucket by thresholds
    ratios = [counts[i] / counts[i - 1] for i in range(1, len(counts)) if counts[i - 1] > 0]
    if not ratios:
        return "O(1)"
    avg = sum(ratios) / len(ratios)
    if avg < 1.15:
        return "O(1)"
    if avg < 1.6:
        return "O(log n)"
    if avg < 2.15:
        return "O(n)"
    if avg < 3.0:
        return "O(n log n)"
    return "O(n^2)"
    # SOLUTION-END bigo-classify


# ======================================================================================
# asymptotic_relation  --  FORMAL limit-based comparison                [CORE TODO]
# ======================================================================================
def asymptotic_relation(f_vals: list[float], g_vals: list[float]) -> str:
    """Given samples of f(n) and g(n) at increasing n, decide the TIGHTEST relation of f
    to g and return one of: "o", "Theta", "omega".

    This is the course's limit test applied to the ratio r(n) = f(n)/g(n):
        * r -> 0         => f = o(g)      (f grows strictly slower)
        * r -> constant  => f = Theta(g)  (same order)
        * r -> infinity  => f = omega(g)  (f grows strictly faster)

    Detect the trend by comparing the LAST ratio to the previous one:
        trend = r(last) / r(second-last)
        trend < 1  and shrinking  -> heading to 0        -> "o"
        trend ~ 1  (settling)     -> heading to a const  -> "Theta"
        trend > 1  and growing    -> heading to infinity -> "omega"

    (Empirical note the course makes: log-factors converge so slowly that pure counting
    can't separate n from n*log n -- that is exactly why we ALSO reason with limits.)

    Big-O target: O(k) in the number of samples.  Concept: asymptotic notation (Week 2).
    """
    # SOLUTION-START bigo-relation | trend = last_ratio / prev_ratio; bucket <0.8 / >1.25 / else
    ratios = [f / g for f, g in zip(f_vals, g_vals) if g != 0]
    if len(ratios) < 2:
        return "Theta"
    trend = ratios[-1] / ratios[-2]
    if trend < 0.8:
        return "o"
    if trend > 1.25:
        return "omega"
    return "Theta"
    # SOLUTION-END bigo-relation


# ======================================================================================
# Quiz support (complete) -- the Oracle asks questions from content.BIGO_QUESTIONS
# ======================================================================================
def is_correct(question: dict, answer: str) -> bool:
    """True if `answer` matches the question's answer (case/space-insensitive)."""
    return answer.strip().lower() == question["answer"].strip().lower()


def questions_by_category(category: str) -> list[dict]:
    return [q for q in content.BIGO_QUESTIONS if q.get("category") == category]
