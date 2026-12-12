import unittest

from advent_of_code_2026.day_12.part import find_fewest_steps


class TestPartsDay12(unittest.TestCase):
    def test_part(self):
        result: int = find_fewest_steps("inputs/day_12/example.txt", "T", 8)
        self.assertEqual(result, 19472200)
