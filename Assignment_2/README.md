# Assignment 2: Closest Camera Traps

Files in this folder:

| File | Purpose |
|---|---|
| `closest.py` | Part A: `closest_pair_brute` and `closest_pair` (divide and conquer) |
| `test_closest.py` | Part B: 12 tests, all passing (`python test_closest.py`) |
| `benchmark.py` | Part C: produces the timing table and both graphs |
| `timing_graph.png`, `crossover.png`, `timing_table.md` | Results of `benchmark.py` |

Everything uses only the standard library (`math`, `random`, `unittest`, `time`). `matplotlib` is needed only for `benchmark.py`.

---

## 1. How the algorithms work (Part A)

**Brute force.** Compare every pair `(i, j)` with `i < j`, keeping the smallest distance. There are n(n−1)/2 pairs, so the time is Θ(n²).

**Divide and conquer.**
1. Attach each point's original index and sort all points by x (done once).
2. **Divide:** split the sorted list in the middle. `mid_x` is the x-value of the dividing line.
3. **Conquer:** recursively find the closest pair in the left half and in the right half. Let δ be the smaller of the two distances.
4. **Combine:** the true closest pair might have one point on each side. Such a pair must lie in the *strip* `|x − mid_x| < δ`. Sort the strip points by y and compare each point only with the points above it whose y is less than δ away. A δ × 2δ box can hold only a constant number of points (at most 7 others), so each point does O(1) comparisons and the strip is checked in O(n).
5. **Base case:** 3 or fewer points are done by brute force.

**Keeping the combine step at O(n).** Sorting the strip at every level would cost O(n log n) per level, giving O(n log² n). Instead, each recursive call returns its points *already sorted by y*, and the parent merges the two lists in O(n) (like merge sort). The strip is then just a filter over that merged list.

---

## 2. Testing (Part B)

Run: `python test_closest.py` → `Ran 12 tests ... OK`.

| Test | What it checks |
|---|---|
| Example from the brief | gives `(1.414..., 0, 5)` |
| 500 random integer inputs, n = 2 to 50 | distance equals brute force; returned indices really give that distance |
| 200 random float inputs | same, with no ties |
| Exactly 2 points (also with unsorted order) | base case and index order `i < j` |
| Duplicate points | answer is 0 with the correct indices |
| All points identical | answer is 0 |
| All points on one vertical line | every point is in the strip; only y separates them |
| All points on one horizontal line | many equal y values |
| Closest pair on opposite sides of the dividing line | each half has distance 10, but the cross pair is 1 apart |
| 100 random inputs with a planted cross-line pair | stress test of the strip step |
| Negative coordinates | sign handling |

---

## 3. Analysis (Part C)

### Recurrence

Let T(n) be the time for n points (after the initial sort).

- Divide: O(1) (slice the list in the middle; the slices cost O(n) in Python, which is still within the Θ(n) term below).
- Conquer: two subproblems of size n/2 → 2T(n/2)
- Combine: merge by y, filter the strip and scan it → Θ(n)

```
T(n) = 2 T(n/2) + Θ(n),   T(1) = Θ(1)
```

### Master Method

Here a = 2, b = 2, f(n) = Θ(n). Compare f(n) with n^(log_b a) = n^(log₂ 2) = n.
Since f(n) = Θ(n^(log_b a)), this is **Case 2**, so

```
T(n) = Θ(n log n)
```

The one-time sort by x costs Θ(n log n) too, so the total is still **Θ(n log n)**. Brute force is Θ(n²).

### Timing results

Each divide and conquer time is the best of 3 runs; brute force is a single run. Points are random floats in [0, 100000]². Brute force was stopped once the next size was predicted to exceed 60 s (the 16,000 run took 27.5 s, and the next size would take about 4× longer, so 32,000 and 64,000 were skipped).

| n | Brute force (s) | Divide and conquer (s) | Ratio brute / D&C |
|---:|---:|---:|---:|
| 1,000 | 0.0984 | 0.0033 | 29.6 |
| 2,000 | 0.4498 | 0.0077 | 58.8 |
| 4,000 | 1.7319 | 0.0185 | 93.7 |
| 8,000 | 7.0286 | 0.0346 | 203.2 |
| 16,000 | 27.4998 | 0.0782 | 351.6 |
| 32,000 | stopped (>60 s) | 0.1708 | - |
| 64,000 | stopped (>60 s) | 0.3761 | - |

![Log-log graph of running times](timing_graph.png)

*Figure 1. Log-log plot. A straight line has slope equal to the exponent of n.*

**Measured slopes** (log-log slope between consecutive sizes): brute force ≈ 1.95 to 2.19 (average about 2.0, matching n²). Divide and conquer ≈ 0.9 to 1.3 (average about 1.1, slightly above 1 as expected for n log n).

### Crossover point

I timed both functions for every even n from 2 to 200 (best of 200 repeats below n = 100, 50 above).

![Crossover graph](crossover.png)

*Figure 2. Time in milliseconds for small n. The dashed line marks the first n after which divide and conquer is always faster.*

**On my machine, divide and conquer becomes faster than brute force at about n = 22.** This number depends on the computer and Python version, so re-run `python benchmark.py` and use your own value in the final report.

---

## 4. Reflection 

**Did my measured growth match the recurrence?** Mostly, yes. The recurrence T(n) = 2T(n/2) + Θ(n) gives Θ(n log n), and on the log-log graph my divide and conquer line had a slope of about 1.1. That's a bit above 1, which is what you'd expect from the extra log factor. Brute force had a slope of about 2, and its time went up roughly 4× each time n doubled (0.1 s at 1,000 points and 27.5 s at 16,000). The divide and conquer slope bounced around between 0.9 and 1.3, probably because the times were only a few milliseconds and things like memory allocation and background programs add noise.

**Why is brute force faster for small n?** Big-O ignores constant factors. Brute force is just two simple loops. My divide and conquer has to sort, attach indices, slice lists, make recursive calls, merge and build the strip, and for small inputs that overhead costs more than the n² comparisons it saves. On my machine it only won from about n = 22. A better version would use brute force once a subproblem is small, say under 15 points.

**Which edge case was hardest?** Duplicate points and points on one vertical line. When there are duplicates, δ becomes 0, so the strip is empty, and it only works because the zero distance is already found inside one half. I also had to be careful with < versus <= so the indices stayed correct and i < j. The test where the closest pair sits across the dividing line was the most useful, because both halves give the wrong answer on their own, so it would fail if my strip step was wrong.

**AI tool use.** I used an AI tool to help produce the code and the first draft of the report. It got the overall algorithm right, but I did not trust it blindly. I checked it by running my own tests, mainly the 500 random comparisons against brute force and the edge cases, and by timing it myself to see whether the growth matched the theory. Writing the tests also helped me understand why the strip only needs a constant number of comparisons per point.

