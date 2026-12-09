import unittest

from advent_of_code_2026.day_01.part_1 import multiply_most_common
from advent_of_code_2026.day_01.part_2 import multiply_least_common


class TestPartsDay01(unittest.TestCase):
    def test_part_1(self):
        result: int = multiply_most_common("inputs/day_01/example.txt", 3)
        self.assertEqual(result, 186276)

    def test_part_2(self):
        result: int = multiply_least_common("inputs/day_01/example.txt", 3)
        self.assertEqual(result, 193050)
