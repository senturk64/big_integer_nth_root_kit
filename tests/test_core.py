import unittest

from big_integer_nth_root_kit import iroot, iroot_exact


class TestIroot(unittest.TestCase):
    def test_small_squares(self):
        for n in range(0, 100):
            self.assertEqual(iroot(n, 2), int(n ** 0.5) if n < 2**52 else 0)

    def test_perfect_powers(self):
        cases = [
            (0, 1, 0),
            (1, 1, 1),
            (2, 1, 2),
            (8, 3, 2),
            (27, 3, 3),
            (1024, 10, 2),
            (10**100, 100, 10),
            (7**300, 300, 7),
        ]
        for n, k, want in cases:
            self.assertEqual(iroot(n, k), want)

    def test_floor_between_powers(self):
        # 2**10 = 1024, 3**10 = 59049
        self.assertEqual(iroot(1023, 10), 1)
        self.assertEqual(iroot(1024, 10), 2)
        self.assertEqual(iroot(59048, 10), 2)
        self.assertEqual(iroot(59049, 10), 3)

    def test_large_huge(self):
        # (10**50 + 1) ** 3 is just above a perfect cube.
        base = 10**50 + 1
        n = base ** 3
        self.assertEqual(iroot(n, 3), base)
        self.assertEqual(iroot(n - 1, 3), base - 1)

    def test_k_equals_one(self):
        self.assertEqual(iroot(0, 1), 0)
        self.assertEqual(iroot(1, 1), 1)
        self.assertEqual(iroot(123456789, 1), 123456789)

    def test_n_zero_and_one(self):
        self.assertEqual(iroot(0, 5), 0)
        self.assertEqual(iroot(1, 5), 1)
        self.assertEqual(iroot(0, 1), 0)

    def test_negative_n_raises(self):
        with self.assertRaises(ValueError):
            iroot(-1, 2)

    def test_k_less_than_one_raises(self):
        with self.assertRaises(ValueError):
            iroot(10, 0)
        with self.assertRaises(ValueError):
            iroot(10, -3)

    def test_non_integer_raises(self):
        with self.assertRaises(TypeError):
            iroot(10.0, 2)
        with self.assertRaises(TypeError):
            iroot(10, 2.0)

    def test_iroot_exact_positive(self):
        self.assertEqual(iroot_exact(27, 3), 3)
        self.assertEqual(iroot_exact(10**100, 100), 10)

    def test_iroot_exact_negative(self):
        with self.assertRaises(ValueError):
            iroot_exact(28, 3)

    def test_iroot_exact_zero(self):
        self.assertEqual(iroot_exact(0, 1), 0)


if __name__ == "__main__":
    unittest.main()
