"""Closest pair of points: brute force and divide and conquer."""
import math


def _dist(p, q):
    return math.sqrt((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2)


def closest_pair_brute(points):
    """Check every pair. Theta(n^2). Returns (d, i, j) with i < j."""
    n = len(points)
    best = (_dist(points[0], points[1]), 0, 1)
    for i in range(n):
        for j in range(i + 1, n):
            d = _dist(points[i], points[j])
            if d < best[0]:
                best = (d, i, j)
    return best


def _merge_by_y(a, b):
    """Merge two lists already sorted by y (each item is (x, y, index))."""
    result = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i][1] <= b[j][1]:
            result.append(a[i])
            i += 1
        else:
            result.append(b[j])
            j += 1
    result.extend(a[i:])
    result.extend(b[j:])
    return result


def _solve(pts):
    """pts is sorted by x. Returns (best, pts_sorted_by_y).
    best = (d, i, j) using the original indices."""
    n = len(pts)

    # Base case: 2 or 3 points, use brute force
    if n <= 3:
        best = None
        for a in range(n):
            for b in range(a + 1, n):
                d = _dist(pts[a], pts[b])
                if best is None or d < best[0]:
                    best = (d, min(pts[a][2], pts[b][2]), max(pts[a][2], pts[b][2]))
        return best, sorted(pts, key=lambda p: p[1])

    # Divide
    mid = n // 2
    mid_x = pts[mid][0]
    left_best, left_y = _solve(pts[:mid])
    right_best, right_y = _solve(pts[mid:])

    # Conquer: best of the two halves, and merge the y-sorted lists
    best = left_best if left_best[0] <= right_best[0] else right_best
    by_y = _merge_by_y(left_y, right_y)

    # Combine: strip of width 2*delta around the dividing line
    delta = best[0]
    strip = [p for p in by_y if abs(p[0] - mid_x) < delta]
    for a in range(len(strip)):
        for b in range(a + 1, len(strip)):
            if strip[b][1] - strip[a][1] >= delta:
                break  # too far apart in y; at most ~7 points checked
            d = _dist(strip[a], strip[b])
            if d < best[0]:
                delta = d
                best = (d, min(strip[a][2], strip[b][2]), max(strip[a][2], strip[b][2]))
    return best, by_y


def closest_pair(points):
    """Divide and conquer, Theta(n log n). Returns (d, i, j) with i < j."""
    # attach original index, sort by x once
    pts = [(p[0], p[1], idx) for idx, p in enumerate(points)]
    pts.sort(key=lambda p: (p[0], p[1]))
    best, _ = _solve(pts)
    return best


if __name__ == "__main__":
    example = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
    print(closest_pair_brute(example))
    print(closest_pair(example))