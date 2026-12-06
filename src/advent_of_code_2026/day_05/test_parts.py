import unittest

from advent_of_code_2026.day_05.part_1 import sum_all_possible_numbers


class TestParts(unittest.TestCase):
    def test_part_1(self):
        result: int = sum_all_possible_numbers("inputs/day_05/example.txt", 3)
        self.assertEqual(result, 4268)

    def test_part_2(self):
        pass
