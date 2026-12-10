import unittest

from advent_of_code_2026.day_10.part_1 import multiply_fewest_instructions


class TestPartsDay10(unittest.TestCase):
    def test_part_1(self):
        result: int = multiply_fewest_instructions("inputs/day_10/example.txt")
        self.assertEqual(result, 48384)

    def test_part_2(self):
        pass
