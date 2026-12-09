import unittest

from advent_of_code_2026.day_08.part_1 import generate_password
from advent_of_code_2026.day_08.part_2 import generate_long_password


class TestPartsDay08(unittest.TestCase):
    def test_part_1(self):
        result: str = generate_password("inputs/day_08/example.txt")
        self.assertEqual(result, "dceacbed")

    def test_part_2(self):
        result: str = generate_long_password("inputs/day_08/example.txt")
        self.assertEqual(result, "edebcaac")
