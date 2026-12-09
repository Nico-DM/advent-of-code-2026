import unittest

from advent_of_code_2026.day_02.part_1 import get_total_distance
from advent_of_code_2026.day_02.part_2 import get_max_distance


class TestPartsDay02(unittest.TestCase):
    def test_part_1(self):
        expected = [16, 11, 30, 35]
        for i in range(4):
            result: int = get_total_distance("inputs/day_02/example.txt", i)
            self.assertEqual(result, expected[i])

    def test_part_2(self):
        expected = [32, 33, 55, 103]
        for i in range(4):
            result: int = get_max_distance("inputs/day_02/example_2.txt", i)
            self.assertEqual(result, expected[i])
