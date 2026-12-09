import unittest

from advent_of_code_2026.day_03.part_1 import count_squares
from advent_of_code_2026.day_03.part_2 import count_rotated_squares


class TestPartsDay03(unittest.TestCase):
    def test_part_1(self):
        expected = [1]*4 + [2]*4 + [5, 30]
        for i in range(len(expected)):
            result: int = count_squares("inputs/day_03/example.txt", i)
            self.assertEqual(result, expected[i])

    def test_part_2(self):
        expected = [1]*4 + [6]*2 + [5, 196]
        for i in range(len(expected)):
            result: int = count_rotated_squares("inputs/day_03/example_2.txt", i)
            self.assertEqual(result, expected[i])
            print(f"{i+1}: {result} == {expected[i]}")
