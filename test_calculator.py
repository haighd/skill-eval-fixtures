import unittest

from calculator import clamp


class ClampTest(unittest.TestCase):
    def test_below_range_returns_lo(self):
        self.assertEqual(clamp(-5, 0, 10), 0)

    def test_above_range_returns_hi(self):
        self.assertEqual(clamp(15, 0, 10), 10)

    def test_within_range_returns_x(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_bounds_are_inclusive(self):
        self.assertEqual(clamp(0, 0, 10), 0)
        self.assertEqual(clamp(10, 0, 10), 10)

    def test_lo_equal_hi(self):
        self.assertEqual(clamp(3, 7, 7), 7)

    def test_floats_and_negative_range(self):
        self.assertEqual(clamp(2.5, 0.0, 1.0), 1.0)
        self.assertEqual(clamp(-7, -5, -1), -5)

    def test_lo_greater_than_hi_raises(self):
        with self.assertRaisesRegex(ValueError, "must not be greater"):
            clamp(5, 10, 0)


if __name__ == "__main__":
    unittest.main()
