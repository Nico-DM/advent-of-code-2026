import unittest

from advent_of_code_2026.day_10.part_1 import multiply_fewest_instructions
from advent_of_code_2026.day_10.part_2 import multiply_fewest_instructions_broadcast


class TestPartsDay10(unittest.TestCase):
    def test_part_1(self):
        result: int = multiply_fewest_instructions("inputs/day_10/example.txt")
        self.assertEqual(result, 48384)

    def test_part_2(self):
        result: int = multiply_fewest_instructions_broadcast("inputs/day_10/example.txt")
        self.assertEqual(result, 21 * 16 * 34)
