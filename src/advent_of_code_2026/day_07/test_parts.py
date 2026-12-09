import unittest

from advent_of_code_2026.day_07.part_1 import find_location as find_part_1
from advent_of_code_2026.day_07.part_2 import find_location as find_part_2


class TestPartsDay07(unittest.TestCase):
    def test_part_1(self):
        result: tuple[int, int] = find_part_1("inputs/day_07/example.txt", "SHOVEL")
        self.assertEqual(result, (10185, 13797))

    def test_part_2(self):
        result: tuple[int, int] = find_part_2("inputs/day_07/example.txt", "H")
        self.assertEqual(result, (10357, 13875))
