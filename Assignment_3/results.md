
### random

| n | quicksort_basic (s) | quicksort_improved (s) | sorted() (s) |
|---:|---:|---:|---:|
| 1,000 | 0.0012 | 0.0016 | 0.00006 |
| 2,000 | 0.0033 | 0.0023 | 0.00018 |
| 4,000 | 0.0059 | 0.0079 | 0.00041 |
| 8,000 | 0.0124 | 0.0162 | 0.00076 |
| 16,000 | 0.0210 | 0.0253 | 0.00208 |
| 32,000 | 0.0345 | 0.0532 | 0.00355 |
| 64,000 | 0.0930 | 0.2273 | 0.00958 |

### sorted

| n | quicksort_basic (s) | quicksort_improved (s) | sorted() (s) |
|---:|---:|---:|---:|
| 1,000 | RecursionError | 0.0010 | 0.00000 |
| 2,000 | RecursionError | 0.0021 | 0.00000 |
| 4,000 | RecursionError | 0.0042 | 0.00001 |
| 8,000 | RecursionError | 0.0100 | 0.00002 |
| 16,000 | RecursionError | 0.0406 | 0.00020 |
| 32,000 | RecursionError | 0.0807 | 0.00015 |
| 64,000 | RecursionError | 0.1729 | 0.00018 |

### duplicates

| n | quicksort_basic (s) | quicksort_improved (s) | sorted() (s) |
|---:|---:|---:|---:|
| 1,000 | 0.0065 | 0.0002 | 0.00003 |
| 2,000 | 0.0286 | 0.0004 | 0.00012 |
| 4,000 | 0.0947 | 0.0020 | 0.00031 |
| 8,000 | 0.3715 | 0.0021 | 0.00047 |
| 16,000 | RecursionError | 0.0042 | 0.00133 |
| 32,000 | RecursionError | 0.0149 | 0.00481 |
| 64,000 | RecursionError | 0.0217 | 0.00361 |

### quicksort_basic on already sorted input (small n, below recursion limit)

| n | time (s) | ratio to previous |
|---:|---:|---:|
| 100 | 0.00034 | - |
| 200 | 0.00174 | 5.1 |
| 400 | 0.00484 | 2.8 |
| 800 | 0.02553 | 5.3 |

### Cutoff experiment (n = 100,000, random, best of 12)

| cutoff | time (s) |
|---:|---:|
| 1 | 0.3808 |
| 4 | 0.3028 |
| 8 | 0.3018 |
| 16 | 0.2716 |
| 32 | 0.2868 |
| 64 | 0.3251 |

Best cutoff: 16. sorted()/list.sort(): 0.0151 s. Ratio best/sorted: 18.0x
