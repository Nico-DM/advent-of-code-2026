import unittest

from advent_of_code_2026.day_05.part_1 import sum_all_possible_numbers
from advent_of_code_2026.day_05.part_2 import sum_all_possible_numbers_with_max_digits


class TestPartsDay05(unittest.TestCase):
    def test_part_1(self):
        result: int = sum_all_possible_numbers("inputs/day_05/example.txt", 3)
        self.assertEqual(result, 4268)

    def test_part_2(self):
        result: int = sum_all_possible_numbers_with_max_digits("inputs/day_05/example.txt", 4)
        self.assertEqual(result, 35332647)
