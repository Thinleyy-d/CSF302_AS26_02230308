"""Tests for sorts.py. Run with:  python test_sorts.py"""
import random
import unittest

from sorts import quicksort_basic, quicksort_improved

SORTS = [("basic", quicksort_basic),
         ("improved", quicksort_improved),
         ("improved cutoff=1", lambda a: quicksort_improved(a, 1)),
         ("improved cutoff=64", lambda a: quicksort_improved(a, 64))]


class TestSorts(unittest.TestCase):

    def check(self, data):
        for name, f in SORTS:
            a = data[:]
            f(a)
            self.assertEqual(a, sorted(data), name)

    def test_random_lists(self):
        random.seed(1)
        for _ in range(500):
            n = random.randint(0, 100)
            self.check([random.randint(-1000, 1000) for _ in range(n)])

    def test_random_with_many_duplicates(self):
        random.seed(2)
        for _ in range(200):
            n = random.randint(0, 100)
            self.check([random.randint(0, 5) for _ in range(n)])

    def test_empty(self):
        self.check([])

    def test_one_element(self):
        self.check([7])

    def test_two_elements(self):
        self.check([2, 1])
        self.check([1, 2])

    def test_all_equal(self):
        self.check([4] * 50)

    def test_already_sorted(self):
        self.check(list(range(200)))

    def test_reverse_sorted(self):
        self.check(list(range(200, 0, -1)))

    def test_negative_numbers(self):
        self.check([-5, -1, -100, 0, 3, -7, -7, 2])
        self.check([-i for i in range(100)])

    def test_sorts_in_place(self):
        a = [3, 1, 2]
        same = a
        self.assertIsNone(quicksort_basic(a))
        self.assertIs(a, same)
        b = [3, 1, 2]
        same = b
        self.assertIsNone(quicksort_improved(b))
        self.assertIs(b, same)
        self.assertEqual(b, [1, 2, 3])

    # ---- the real-data problems ----
    def test_improved_handles_large_sorted_input(self):
        data = list(range(50000))
        a = data[:]
        quicksort_improved(a)
        self.assertEqual(a, data)

    def test_improved_handles_large_reverse_input(self):
        a = list(range(50000, 0, -1))
        quicksort_improved(a)
        self.assertEqual(a, sorted(a))

    def test_improved_handles_large_duplicates(self):
        random.seed(3)
        data = [random.randint(0, 9) for _ in range(50000)]
        a = data[:]
        quicksort_improved(a)
        self.assertEqual(a, sorted(data))

    def test_basic_crashes_on_large_sorted_input(self):
        # documents the bug from the scenario: recursion depth ~ n
        with self.assertRaises(RecursionError):
            quicksort_basic(list(range(5000)))


if __name__ == "__main__":
    unittest.main()