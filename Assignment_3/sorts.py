"""Assignment 3: Fixing a slow quicksort.

quicksort_basic    - Lomuto partition, last element as pivot
quicksort_improved - random pivot, insertion sort for small parts,
                     recurse on the smaller part and loop on the larger part
Both sort the list in place (they return None).
"""
import random


# ---------------- basic version ----------------

def _partition_lomuto(a, lo, hi):
    """Lomuto partition using the last element as the pivot."""
    pivot = a[hi]
    i = lo - 1
    for j in range(lo, hi):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[hi] = a[hi], a[i + 1]
    return i + 1


def _quicksort_basic(a, lo, hi):
    if lo < hi:
        p = _partition_lomuto(a, lo, hi)
        _quicksort_basic(a, lo, p - 1)
        _quicksort_basic(a, p + 1, hi)


def quicksort_basic(a):
    """Textbook quicksort. Can be Theta(n^2) and can hit RecursionError."""
    _quicksort_basic(a, 0, len(a) - 1)


# ---------------- improved version ----------------

def _insertion_sort(a, lo, hi):
    """Insertion sort on a[lo..hi] (inclusive)."""
    for i in range(lo + 1, hi + 1):
        key = a[i]
        j = i - 1
        while j >= lo and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key


def _partition_three_way(a, lo, hi):
    """Pick a random pivot and split a[lo..hi] into three parts:
         a[lo..lt-1]  < pivot
         a[lt..gt]    == pivot   (already in the right place)
         a[gt+1..hi]  > pivot
    Returns (lt, gt). Using three parts means repeated values are
    not sorted again and again."""
    r = random.randint(lo, hi)
    pivot = a[r]
    lt = lo
    i = lo
    gt = hi
    while i <= gt:
        if a[i] < pivot:
            a[lt], a[i] = a[i], a[lt]
            lt += 1
            i += 1
        elif a[i] > pivot:
            a[i], a[gt] = a[gt], a[i]
            gt -= 1
        else:
            i += 1
    return lt, gt


def _quicksort_improved(a, lo, hi, cutoff):
    while hi - lo + 1 > cutoff:
        lt, gt = _partition_three_way(a, lo, hi)
        left_size = lt - lo
        right_size = hi - gt
        # recurse on the smaller part, loop on the larger part
        # so the recursion depth is at most log2(n)
        if left_size < right_size:
            _quicksort_improved(a, lo, lt - 1, cutoff)
            lo = gt + 1
        else:
            _quicksort_improved(a, gt + 1, hi, cutoff)
            hi = lt - 1
    _insertion_sort(a, lo, hi)  # part has size <= cutoff


def quicksort_improved(a, cutoff=16):
    """Random pivot + 3-way partition + insertion sort for small parts."""
    _quicksort_improved(a, 0, len(a) - 1, cutoff)


if __name__ == "__main__":
    x = [5, 2, 9, 1, 5, 6, -3, 0]
    y = x[:]
    quicksort_basic(x)
    quicksort_improved(y)
    print(x, y)