"""Timing experiments for Part C. Produces timing_table.md, timing_graph.png, crossover.png"""
import random
import time

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from closest import closest_pair, closest_pair_brute

random.seed(42)
LIMIT = 60.0  # seconds


def make_points(n):
    return [(random.uniform(0, 100000), random.uniform(0, 100000)) for _ in range(n)]


def timeit(f, pts, repeats):
    best = float("inf")
    for _ in range(repeats):
        t = time.perf_counter()
        f(pts)
        best = min(best, time.perf_counter() - t)
    return best


# ---- Table: n = 1000 ... 64000 ----
sizes = [1000 * 2 ** k for k in range(7)]
rows = []
brute_stopped = False
prev_brute = None
for n in sizes:
    pts = make_points(n)
    dc = timeit(closest_pair, pts, 3)
    brute = None
    if not brute_stopped:
        # brute force is ~4x slower each time n doubles; skip if it would pass 60 s
        if prev_brute is not None and prev_brute * 4 > LIMIT:
            brute_stopped = True
        else:
            brute = timeit(closest_pair_brute, pts, 1)
            prev_brute = brute
            if brute > LIMIT:
                brute_stopped = True
    rows.append((n, brute, dc))
    print(n, brute, dc, flush=True)

with open("timing_table.md", "w") as f:
    f.write("| n | Brute force (s) | Divide and conquer (s) | Ratio brute / D&C |\n")
    f.write("|---:|---:|---:|---:|\n")
    for n, b, d in rows:
        if b is None:
            f.write(f"| {n:,} | stopped (>60 s) | {d:.4f} | - |\n")
        else:
            f.write(f"| {n:,} | {b:.4f} | {d:.4f} | {b / d:.1f} |\n")

# ---- Log-log graph ----
bn = [n for n, b, d in rows if b is not None]
bt = [b for n, b, d in rows if b is not None]
plt.figure(figsize=(7, 5))
plt.loglog(bn, bt, "o-", label="Brute force  (Θ(n²))")
plt.loglog([r[0] for r in rows], [r[2] for r in rows], "s-", label="Divide and conquer  (Θ(n log n))")
plt.xlabel("n (number of points)")
plt.ylabel("Time (seconds)")
plt.title("Running time of closest pair algorithms (log-log)")
plt.grid(True, which="both", alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("timing_graph.png", dpi=150)

# ---- Slopes between consecutive points ----
import math
def slopes(ns, ts):
    return [math.log(ts[i + 1] / ts[i]) / math.log(ns[i + 1] / ns[i]) for i in range(len(ns) - 1)]
print("brute slopes", slopes(bn, bt))
print("dc slopes", slopes([r[0] for r in rows], [r[2] for r in rows]))

# ---- Crossover ----
cn = list(range(2, 201, 2))
cb, cd = [], []
for n in cn:
    pts = make_points(n)
    reps = 200 if n < 100 else 50
    # repeat inside the timer for tiny inputs
    cb.append(timeit(closest_pair_brute, pts, reps))
    cd.append(timeit(closest_pair, pts, reps))
# smallest n from which D&C stays faster for every larger tested n
cross = None
for i in range(len(cn)):
    if all(cd[k] < cb[k] for k in range(i, len(cn))):
        cross = cn[i]
        break
print("crossover", cross)
plt.figure(figsize=(7, 5))
plt.plot(cn, [t * 1000 for t in cb], label="Brute force")
plt.plot(cn, [t * 1000 for t in cd], label="Divide and conquer")
if cross:
    plt.axvline(cross, color="grey", linestyle="--", label=f"crossover n ≈ {cross}")
plt.xlabel("n (number of points)")
plt.ylabel("Time (milliseconds)")
plt.title("Finding the crossover point")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("crossover.png", dpi=150)
with open("crossover.txt", "w") as f:
    f.write(str(cross))