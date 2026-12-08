import unittest

from advent_of_code_2026.day_07.part_1 import find_location


class TestParts(unittest.TestCase):
    def test_part_1(self):
        result: tuple[int, int] = find_location("inputs/day_07/example.txt", "SHOVEL")
        self.assertEqual(result, (10185, 13797))

    def test_part_2(self):
        pass
