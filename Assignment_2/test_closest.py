"""Tests for closest.py. Run with:  python test_closest.py   (or pytest)"""
import math
import random
import unittest

from closest import closest_pair, closest_pair_brute


def check_valid(points, result):
    """The returned indices must really give the returned distance."""
    d, i, j = result
    assert 0 <= i < j < len(points)
    real = math.dist(points[i], points[j])
    assert abs(real - d) < 1e-9


class TestClosest(unittest.TestCase):

    def test_example_from_brief(self):
        pts = [(2, 3), (12, 30), (40, 50), (5, 1), (12, 10), (3, 4)]
        d, i, j = closest_pair(pts)
        self.assertAlmostEqual(d, math.sqrt(2))
        self.assertEqual((i, j), (0, 5))

    def test_random_against_brute(self):
        random.seed(1)
        for _ in range(500):
            n = random.randint(2, 50)
            pts = [(random.randint(0, 100), random.randint(0, 100)) for _ in range(n)]
            fast = closest_pair(pts)
            slow = closest_pair_brute(pts)
            self.assertAlmostEqual(fast[0], slow[0])
            check_valid(pts, fast)

    def test_random_floats(self):
        random.seed(2)
        for _ in range(200):
            n = random.randint(2, 50)
            pts = [(random.random() * 100, random.random() * 100) for _ in range(n)]
            self.assertAlmostEqual(closest_pair(pts)[0], closest_pair_brute(pts)[0])

    def test_exactly_two_points(self):
        pts = [(5, 5), (8, 9)]
        self.assertEqual(closest_pair(pts), (5.0, 0, 1))
        self.assertEqual(closest_pair_brute(pts), (5.0, 0, 1))

    def test_two_points_unsorted_order(self):
        pts = [(10, 10), (0, 0)]     # index order differs from x order
        d, i, j = closest_pair(pts)
        self.assertEqual((i, j), (0, 1))

    def test_duplicate_points(self):
        pts = [(1, 1), (9, 9), (4, 7), (9, 9), (20, 3)]
        d, i, j = closest_pair(pts)
        self.assertEqual(d, 0)
        self.assertEqual((i, j), (1, 3))

    def test_all_points_identical(self):
        pts = [(3, 3)] * 10
        self.assertEqual(closest_pair(pts)[0], 0)

    def test_vertical_line(self):
        pts = [(7, y) for y in [0, 50, 13, 90, 14, 70, 31]]
        d, i, j = closest_pair(pts)
        self.assertAlmostEqual(d, 1)
        self.assertEqual({pts[i][1], pts[j][1]}, {13, 14})

    def test_horizontal_line(self):
        pts = [(x, 4) for x in [0, 50, 13, 90, 14, 70, 31]]
        self.assertAlmostEqual(closest_pair(pts)[0], 1)

    def test_closest_pair_across_dividing_line(self):
        # Left half and right half each have a far-apart pair (distance 10),
        # but the two points either side of the divide are only 1 apart.
        pts = [(0, 0), (0, 10), (4, 5), (5, 5), (9, 0), (9, 10)]
        d, i, j = closest_pair(pts)
        self.assertAlmostEqual(d, 1)
        self.assertEqual({pts[i], pts[j]}, {(4, 5), (5, 5)})

    def test_across_line_many_points(self):
        random.seed(3)
        for _ in range(100):
            left = [(random.randint(0, 40), random.randint(0, 1000)) for _ in range(20)]
            right = [(random.randint(60, 100), random.randint(0, 1000)) for _ in range(20)]
            left.append((49, 500))
            right.append((50, 500))
            pts = left + right
            random.shuffle(pts)
            self.assertAlmostEqual(closest_pair(pts)[0], closest_pair_brute(pts)[0])

    def test_negative_coordinates(self):
        pts = [(-5, -5), (-4, -5), (10, 10), (-20, 3)]
        self.assertAlmostEqual(closest_pair(pts)[0], 1)


if __name__ == "__main__":
    unittest.main()