"""
0/1 Knapsack — greedy heuristic by value-to-weight ratio.

Sort items by decreasing v/w, then take each item if it still fits.
This does not guarantee optimality for 0/1 knapsack (unlike fractional knapsack),
but it is a standard fast approximation for comparison with DP.
"""

from typing import List, Tuple


def knapsack_greedy(weights: List[int], values: List[int], capacity: int) -> Tuple[int, List[int]]:
    """
    Greedy 0/1 knapsack by ratio ordering.

    Returns (total_value, taken_flags).
    """
    n = len(weights)
    if n == 0 or capacity <= 0:
        return 0, [0] * n

    # Sort indices by value/weight ratio (higher first); stable tie-breaking by index
    idxs = list(range(n))

    def ratio(j: int) -> float:
        w = weights[j]
        return float("inf") if w == 0 else values[j] / w

    idxs.sort(key=lambda j: (-ratio(j), j))

    taken = [0] * n
    total_value = 0
    used_weight = 0
    for j in idxs:
        w_j = weights[j]
        if used_weight + w_j <= capacity:
            taken[j] = 1
            total_value += values[j]
            used_weight += w_j

    return total_value, taken
