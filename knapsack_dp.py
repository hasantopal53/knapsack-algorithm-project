"""
0/1 Knapsack — optimal solution via dynamic programming.

Recurrence (0/1, integral weights):
  Let dp[w] be the best value achievable with total weight limit w.
  Processing each item once, iterate w from high to low so each item is used at most once.

Time: O(n * capacity), Space: O(capacity).
"""

from typing import List


def knapsack_dp(weights: List[int], values: List[int], capacity: int) -> int:
    """Return the maximum total value for the 0/1 knapsack instance."""
    n = len(weights)
    if n == 0 or capacity <= 0:
        return 0

    dp = [0] * (capacity + 1)
    for i in range(n):
        w_i, v_i = weights[i], values[i]
        # Descending w ensures we combine with states from before considering item i.
        for w in range(capacity, w_i - 1, -1):
            cand = dp[w - w_i] + v_i
            if cand > dp[w]:
                dp[w] = cand
    return dp[capacity]
