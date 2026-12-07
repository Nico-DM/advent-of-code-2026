import unittest

from advent_of_code_2026.day_06.part_1 import find_middle_light


class TestParts(unittest.TestCase):
    def test_part_1(self):
        result: int = find_middle_light("inputs/day_06/example.txt")
        self.assertEqual(result, 6)

    def test_part_2(self):
        pass
