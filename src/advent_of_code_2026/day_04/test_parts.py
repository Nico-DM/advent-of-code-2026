import unittest

from advent_of_code_2026.day_04.part_01 import calculate_min_instructions
from advent_of_code_2026.day_04.part_02 import calculate_single_min_instructions


class TestPartsDay04(unittest.TestCase):
    def test_part_1(self):
        result: int = calculate_min_instructions("inputs/day_04/example.txt")
        self.assertEqual(result, 16)

    def test_part_2(self):
        result: int = calculate_single_min_instructions("inputs/day_04/example_2.txt")
        self.assertEqual(result, 16)
