import unittest

from advent_of_code_2026.day_06.part_1 import find_middle_light
from advent_of_code_2026.day_06.part_2 import find_light_coordinates


class TestPartsDay06(unittest.TestCase):
    def test_part_1(self):
        result: int = find_middle_light("inputs/day_06/example.txt")
        self.assertEqual(result, 6)

    def test_part_2(self):
        result: tuple[int, int] = find_light_coordinates("inputs/day_06/example.txt", (11, 20), (10, 22), (12, 20), "7")
        self.assertEqual(result, (12,22))
