import unittest

from advent_of_code_2026.day_11.part_1 import find_location


class TestPartsDay11(unittest.TestCase):
    def test_part_1(self):
        result: int = find_location("inputs/day_11/example.txt", 2026)
        self.assertEqual(result, 3545)

    def test_part_2(self):
        pass
