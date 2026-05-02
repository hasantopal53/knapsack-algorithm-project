"""
Random knapsack instances for experiments.

Each item has integer weight and value. Capacity is derived from the instance
so that (i) at least the heaviest item can fit and (ii) DP stays tractable for
large N by capping effective capacity.
"""

import random
from typing import List, Optional, Tuple


def generate_instance(
    n: int,
    seed: Optional[int] = 42,
    weight_low: int = 1,
    weight_high: int = 100,
    value_low: int = 1,
    value_high: int = 100,
) -> Tuple[List[int], List[int], int]:
    """
    Build one random 0/1 knapsack instance with n items.

    Returns (weights, values, capacity).
    """
    if seed is not None:
        random.seed(seed + n)  # reproducible but distinct per n

    weights = [random.randint(weight_low, weight_high) for _ in range(n)]
    values = [random.randint(value_low, value_high) for _ in range(n)]
    total_w = sum(weights)

    # Fraction of total weight: keeps instances non-trivial.
    frac_cap = total_w // 6
    # Grows with n but DP cost is O(n * W); hard-cap keeps N=10_000 practical.
    linear_cap = 2000 + 4 * n
    capacity_hard_cap = 22_000
    capacity = min(frac_cap, linear_cap, capacity_hard_cap)
    capacity = max(capacity, max(weights))

    return weights, values, capacity
