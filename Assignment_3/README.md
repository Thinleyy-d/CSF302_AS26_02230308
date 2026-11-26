# Assignment 3: Fixing a Slow Quicksort

**AI tool disclosure:** I used Claude (an AI assistant) to help write the code, the tests, the benchmark script and a first draft of this report. I ran everything on my own computer and checked all the sorts against Python's `sorted()` (the brute-force check) before using any results. *(Edit this line so it describes what you actually did.)*

**Files:** `sorts.py` (Part A), `test_sorts.py` (Part B), `benchmark.py` (Part C, makes `results.md` and the graphs).
Run `python test_sorts.py` for the tests and `python benchmark.py` for the timings (about 20 seconds).

---

## 1. What I implemented (Part A)

**`quicksort_basic(a)`** is the textbook version. It uses the Lomuto partition with the last element as the pivot and recurses on both sides.

**`quicksort_improved(a, cutoff=16)`** has three changes:
1. **Random pivot.** The pivot is picked with `random.randint`, so no fixed input order is always bad.
2. **Insertion sort for small parts.** Any part of size ≤ `cutoff` is finished with insertion sort.
3. **Smaller part first.** The function recurses on the smaller part and loops on the larger one. The smaller part is at most half the size each time, so the recursion depth is at most log₂ n.

I also made one choice that the brief did not ask for. My improved version uses a **three-way partition** (less than, equal to, and greater than the pivot) instead of Lomuto. The scenario says the bank data has many repeated amounts. Lomuto with a random pivot still handles a block of equal values badly, so I used three-way partitioning to deal with the duplicates. It makes each partition a little slower on random data (see the results below).

## 2. Testing (Part B)

`python test_sorts.py` runs 14 tests and all pass. Every test compares the result with `sorted()`.

- 500 random lists (length 0 to 100, values -1000 to 1000), and 200 lists with many repeated values
- Edge cases: empty list, one element, two elements, all equal, already sorted, reverse sorted, negative numbers
- Cutoff 1 and cutoff 64 are tested as well as the default 16
- A check that both functions sort **in place** (same list object, return `None`)
- `quicksort_improved` on sorted, reverse sorted and duplicate-heavy lists with 50,000 elements (no crash)
- A test that `quicksort_basic` **does** raise `RecursionError` on a sorted list of 5,000 elements. This keeps the bug from the scenario on record.

## 3. Analysis (Part C)

### Timing results

Best of 3 runs (the basic version on sorted and duplicate data was run once, because it crashes or is slow). Times are in seconds. "RecursionError" means the program crashed with Python's default recursion limit of 1000. The last column, `sorted()`, uses Python's built-in sort and is only there for reference. Exact times change a little from run to run.

**Random input**

| n | quicksort_basic (s) | quicksort_improved (s) | sorted() (s) |
|---:|---:|---:|---:|
| 1,000 | 0.0012 | 0.0015 | 0.00009 |
| 2,000 | 0.0029 | 0.0036 | 0.00026 |
| 4,000 | 0.0058 | 0.0078 | 0.00058 |
| 8,000 | 0.0137 | 0.0183 | 0.00131 |
| 16,000 | 0.0291 | 0.0397 | 0.00296 |
| 32,000 | 0.0611 | 0.0538 | 0.00499 |
| 64,000 | 0.0824 | 0.1653 | 0.01396 |

**Already sorted input**

| n | quicksort_basic (s) | quicksort_improved (s) | sorted() (s) |
|---:|---:|---:|---:|
| 1,000 | RecursionError | 0.0016 | 0.00000 |
| 2,000 | RecursionError | 0.0034 | 0.00001 |
| 4,000 | RecursionError | 0.0051 | 0.00001 |
| 8,000 | RecursionError | 0.0101 | 0.00002 |
| 16,000 | RecursionError | 0.0361 | 0.00005 |
| 32,000 | RecursionError | 0.0491 | 0.00007 |
| 64,000 | RecursionError | 0.1032 | 0.00017 |

**Many duplicates (values 0 to 9)**

| n | quicksort_basic (s) | quicksort_improved (s) | sorted() (s) |
|---:|---:|---:|---:|
| 1,000 | 0.0035 | 0.0002 | 0.00004 |
| 2,000 | 0.0130 | 0.0004 | 0.00012 |
| 4,000 | 0.0495 | 0.0009 | 0.00027 |
| 8,000 | 0.2239 | 0.0024 | 0.00072 |
| 16,000 | RecursionError | 0.0037 | 0.00162 |
| 32,000 | RecursionError | 0.0098 | 0.00267 |
| 64,000 | RecursionError | 0.0144 | 0.00515 |

![Timing graphs](timing_graphs.png)

*Figure 1. Log-log graphs of time against n for each input type. A red cross marks where `quicksort_basic` crashed.*

What the tables show:
- On **random data** the basic version works fine and is actually a bit faster than my improved version (usually about 1.3× faster in my runs).
- On **sorted data** the basic version crashed at every size from n = 1,000.
- On **duplicates** the basic version got much slower very fast (about 4× each time n doubled, which is quadratic growth) and then crashed from n = 16,000. The improved version stayed fast.

### Why `quicksort_basic` is slow on sorted data

With the last element as pivot, a sorted list always has its **largest** element as the pivot. Lomuto puts everything else on the left, so the split is 0 and n−1 instead of roughly n/2 and n/2. Each call does Θ(n) work for partitioning, then recurses on a list that is only 1 element shorter:

```
T(n) = T(n − 1) + Θ(n)
     = Θ(n) + Θ(n−1) + ... + Θ(1)
     = Θ(n²)
```

The recursion also goes n levels deep, because each call calls one more call. Python's default limit is 1000, which is why n = 1,000 already crashed with `RecursionError`.

To see the quadratic time itself, I timed the basic version on sorted input for small sizes that stay below the limit:

| n | time (s) | ratio to previous |
|---:|---:|---:|
| 100 | 0.00025 | - |
| 200 | 0.00102 | 4.1 |
| 400 | 0.00412 | 4.0 |
| 800 | 0.01735 | 4.2 |

Doubling n makes the time about 4× bigger, which is what Θ(n²) predicts.

![Quadratic growth](basic_sorted_quadratic.png)

*Figure 2. `quicksort_basic` on sorted input (log-log). The measured line follows the n² reference line.*

The duplicates case is similar. With only 10 different values, a long block of equal values is split as 0 and k−1 again and again, so the same problem happens inside each block.

### Choosing the cutoff (n = 100,000 random values)

I ran each cutoff 12 times, rotating through the cutoffs on each round so that background activity on my computer affected them all equally, and kept the best time.

| cutoff | time (s) |
|---:|---:|
| 1 | 0.2369 |
| 4 | 0.2052 |
| 8 | 0.1898 |
| **16** | **0.1822** |
| 32 | 0.1846 |
| 64 | 0.2038 |

![Cutoff graph](cutoff_graph.png)

*Figure 3. Time of `quicksort_improved` for different cutoffs.*

**Chosen cutoff: 16.** It was the fastest and cutoff 32 was almost the same. Cutoff 1 (no insertion sort) was about 30% slower. The differences between 8, 16 and 32 are small, so any value between 8 and 32 would be fine. My first run of this experiment gave different numbers (cutoff 4 looked best and cutoff 8 looked worst), which was just noise, and that is why I repeated it with more runs.

### Comparison with `sorted()`

At n = 100,000 random values, my best version (cutoff 16) took 0.182 s and `sorted()` took 0.018 s, so `sorted()` was about **10× faster**. On already sorted data the gap is far bigger (at n = 64,000, 0.103 s against 0.00017 s, about 600×), because Python's sort notices the list is already in order and finishes in one pass.

---

## 4. Reflection (Part D)

**Why did the basic quicksort fail on sorted data, and which assumption broke?** The average-case analysis of quicksort assumes the pivot splits the list roughly evenly, which holds if all input orders are equally likely. With the last element as pivot, a sorted list gives the biggest value as pivot every time, so the split is 0 and n−1. That gives T(n) = T(n−1) + Θ(n) = Θ(n²), and a recursion depth of n, which is why Python crashed with `RecursionError` at n = 1,000. Real bank data is not random, because it often arrives sorted and has many repeated amounts. The duplicates case broke the same assumption (the splits were bad because of equal values) and basic quicksort slowed down about 4× each time n doubled, then crashed at n = 16,000.

**Why does insertion sort for small parts make quicksort faster?** Θ(n²) only describes growth as n gets large. For parts of about 16 elements, insertion sort has very little overhead: no function calls, no random numbers and no partition steps, and it works well on short lists. Quicksort's recursive calls cost more than that for tiny parts, and most of the calls happen at the bottom of the recursion. My cutoff results show this: cutoff 1 took 0.237 s and cutoff 16 took 0.182 s. The benefit was modest (about 20 to 25%), and past about 32 elements insertion sort's n² cost starts to hurt (cutoff 64 was slower again).

**Why is `sorted()` still faster?** Python's `sorted()` is Timsort written in C. Both it and my quicksort do about n log n comparisons on random data, so the algorithm is not the main reason for the 10× gap I measured on random data. Most of it comes from the language: my code runs as interpreted Python (every comparison, swap and index is slow), while `sorted()` runs compiled C code. On sorted data, though, the gap grows to about 600× because of the algorithm: Timsort detects existing runs and takes about n steps, while my quicksort still does n log n work. So on random data it is mostly the language, and on sorted data the algorithm matters too.

**AI tool.** The AI tool wrote a working first version, but I did not trust it without checking. Its first benchmark gave a noisy cutoff result (it made cutoff 8 look worst), so I reran the experiment with more repeats. I verified the sorts using the `sorted()` comparison on 500+ random lists and the edge cases. The tests also confirmed that `quicksort_basic` really crashes on sorted input, which is the bug in the scenario. The AI tool also chose three-way partitioning for the improved version. I checked that this fixed the duplicates case by timing it against the basic version.

---

## 5. How to run

```bash
python sorts.py          # small demo
python test_sorts.py     # all tests
python benchmark.py      # recreates results.md and all graphs
```