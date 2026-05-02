"""
Run experiments: DP vs greedy on random instances (N = 100, 1000, 5000, 10000).

Measures runtime, solution value, and greedy/optimal ratio; saves matplotlib plots.
"""

import time
from pathlib import Path

import matplotlib.pyplot as plt

from data_generator import generate_instance
from knapsack_dp import knapsack_dp
from knapsack_greedy import knapsack_greedy

# Problem sizes (course doc örnekleri: 100, 1000, 10_000; ara ölçek için 5000 de var)
NS = [100, 1000, 5000, 10000]
RESULTS_DIR = Path(__file__).resolve().parent / "results"


def time_call(fn, *args, **kwargs):
    """Return (seconds_elapsed, fn_result)."""
    t0 = time.perf_counter()
    out = fn(*args, **kwargs)
    t1 = time.perf_counter()
    return t1 - t0, out


def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    dp_times = []
    greedy_times = []
    dp_values = []
    greedy_values = []
    ratios = []

    print("Knapsack experiment: Dynamic Programming vs Greedy (value/weight ratio)\n")
    print(f"{'N':>6} {'Capacity':>10} {'DP value':>12} {'Greedy val':>12} {'Ratio G/O':>12} {'DP time (s)':>14} {'Greedy (s)':>14}")
    print("-" * 92)

    for n in NS:
        weights, values, capacity = generate_instance(n)

        t_dp, v_dp = time_call(knapsack_dp, weights, values, capacity)
        t_g, (v_g, _) = time_call(knapsack_greedy, weights, values, capacity)

        dp_times.append(t_dp)
        greedy_times.append(t_g)
        dp_values.append(v_dp)
        greedy_values.append(v_g)
        ratio = v_g / v_dp if v_dp > 0 else float("nan")
        ratios.append(ratio)

        print(
            f"{n:6d} {capacity:10d} {v_dp:12d} {v_g:12d} {ratio:12.4f} {t_dp:14.6f} {t_g:14.6f}"
        )

    print()
    print("Approximation ratio = greedy_value / optimal_value (closer to 1.0 is better).")

    # --- Plots ---
    fig1, ax1 = plt.subplots(figsize=(7, 4))
    ax1.plot(NS, dp_times, marker="o", label="Dynamic Programming")
    ax1.plot(NS, greedy_times, marker="s", label="Greedy")
    ax1.set_xlabel("N (number of items)")
    ax1.set_ylabel("Execution time (seconds)")
    ax1.set_title("Execution Time vs Problem Size")
    ax1.legend()
    ax1.grid(True, linestyle="--", alpha=0.4)
    fig1.tight_layout()
    fig1.savefig(RESULTS_DIR / "time_vs_n.png", dpi=150)
    plt.close(fig1)

    x = range(len(NS))
    width = 0.35
    fig2, ax2 = plt.subplots(figsize=(7, 4))
    ax2.bar([i - width / 2 for i in x], dp_values, width, label="DP (optimal)")
    ax2.bar([i + width / 2 for i in x], greedy_values, width, label="Greedy")
    ax2.set_xticks(list(x))
    ax2.set_xticklabels([str(n) for n in NS])
    ax2.set_xlabel("N")
    ax2.set_ylabel("Total value")
    ax2.set_title("Solution Value: Optimal vs Greedy")
    ax2.legend()
    ax2.grid(True, axis="y", linestyle="--", alpha=0.4)
    fig2.tight_layout()
    fig2.savefig(RESULTS_DIR / "value_comparison.png", dpi=150)
    plt.close(fig2)

    print(f"\nFigures saved under: {RESULTS_DIR}")


if __name__ == "__main__":
    main()
