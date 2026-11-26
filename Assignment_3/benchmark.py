"""Part C experiments. Writes tables (results.md) and graphs (png)."""
import random
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sorts import quicksort_basic, quicksort_improved

random.seed(7)
SIZES = [1000 * 2 ** k for k in range(7)]
KINDS = ["random", "sorted", "duplicates"]


def make(kind, n):
    if kind == "random":
        return [random.randint(0, 10 ** 6) for _ in range(n)]
    if kind == "sorted":
        return list(range(n))
    return [random.randint(0, 9) for _ in range(n)]


def time_sort(f, data, repeats=3):
    """Best time of several runs. Returns seconds or 'RecursionError'."""
    best = float("inf")
    for _ in range(repeats):
        a = data[:]
        t = time.perf_counter()
        try:
            f(a)
        except RecursionError:
            return "RecursionError"
        best = min(best, time.perf_counter() - t)
        assert a == sorted(data)
    return best


out = open("results.md", "w")
results = {}
for kind in KINDS:
    out.write(f"\n### {kind}\n\n| n | quicksort_basic (s) | quicksort_improved (s) | sorted() (s) |\n|---:|---:|---:|---:|\n")
    results[kind] = {"basic": [], "improved": [], "builtin": []}
    for n in SIZES:
        data = make(kind, n)
        b = time_sort(quicksort_basic, data, 1 if kind != "random" else 3)
        i = time_sort(quicksort_improved, data)
        s = time_sort(lambda a: a.sort(), data)
        results[kind]["basic"].append(b)
        results[kind]["improved"].append(i)
        results[kind]["builtin"].append(s)
        fb = b if isinstance(b, str) else f"{b:.4f}"
        out.write(f"| {n:,} | {fb} | {i:.4f} | {s:.5f} |\n")
        print(kind, n, b, i, s, flush=True)

# ---- graphs: one panel per input type ----
fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
for ax, kind in zip(axes, KINDS):
    r = results[kind]
    ok = [(n, t) for n, t in zip(SIZES, r["basic"]) if not isinstance(t, str)]
    if ok:
        ax.loglog([p[0] for p in ok], [p[1] for p in ok], "o-", label="quicksort_basic")
    crashed = [n for n, t in zip(SIZES, r["basic"]) if isinstance(t, str)]
    if crashed:
        ax.plot(crashed, [r["improved"][SIZES.index(n)] for n in crashed], "rx", markersize=10,
                label="basic crashed (RecursionError)")
    ax.loglog(SIZES, r["improved"], "s-", label="quicksort_improved")
    ax.loglog(SIZES, r["builtin"], "^-", label="sorted()/list.sort()")
    ax.set_title(f"Input: {kind}")
    ax.set_xlabel("n")
    ax.set_ylabel("time (s)")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig("timing_graphs.png", dpi=150)

# ---- slow case: sorted input below the recursion limit ----
small = [100, 200, 400, 800]
out.write("\n### quicksort_basic on already sorted input (small n, below recursion limit)\n\n| n | time (s) | ratio to previous |\n|---:|---:|---:|\n")
prev = None
small_t = []
for n in small:
    t = time_sort(quicksort_basic, list(range(n)), 5)
    small_t.append(t)
    out.write(f"| {n} | {t:.5f} | {'-' if prev is None else f'{t / prev:.1f}'} |\n")
    prev = t
plt.figure(figsize=(6, 4.5))
plt.loglog(small, small_t, "o-", label="measured")
plt.loglog(small, [small_t[0] * (n / small[0]) ** 2 for n in small], "--", label="n² reference")
plt.xlabel("n")
plt.ylabel("time (s)")
plt.title("quicksort_basic on sorted input")
plt.legend()
plt.grid(True, which="both", alpha=0.3)
plt.tight_layout()
plt.savefig("basic_sorted_quadratic.png", dpi=150)

# ---- cutoff experiment ----
N = 100000
cutoffs = [1, 4, 8, 16, 32, 64]
data = [random.randint(0, 10 ** 6) for _ in range(N)]
out.write(f"\n### Cutoff experiment (n = {N:,}, random, best of 12)\n\n| cutoff | time (s) |\n|---:|---:|\n")
# interleave the cutoffs and repeat, so background noise hits all of them equally
best = {c: float("inf") for c in cutoffs}
for rnd in range(12):
    for c in cutoffs:
        a = data[:]
        t = time.perf_counter()
        quicksort_improved(a, c)
        best[c] = min(best[c], time.perf_counter() - t)
cut_t = [best[c] for c in cutoffs]
for c, t in zip(cutoffs, cut_t):
    out.write(f"| {c} | {t:.4f} |\n")
best_c = cutoffs[cut_t.index(min(cut_t))]
tb = time_sort(lambda a: a.sort(), data, 12)
out.write(f"\nBest cutoff: {best_c}. sorted()/list.sort(): {tb:.4f} s. Ratio best/sorted: {min(cut_t) / tb:.1f}x\n")
plt.figure(figsize=(6, 4.5))
plt.bar([str(c) for c in cutoffs], cut_t)
plt.xlabel("cutoff")
plt.ylabel("time (s)")
plt.title(f"quicksort_improved, n = {N:,} random")
plt.tight_layout()
plt.savefig("cutoff_graph.png", dpi=150)
out.close()