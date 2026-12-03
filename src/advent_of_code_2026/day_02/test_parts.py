import unittest

from advent_of_code_2026.day_02.part_1 import get_total_distance


class TestParts(unittest.TestCase):
    def test_part_1(self):
        expected = [16, 11, 30, 35]
        for i in range(4):
            result: int = get_total_distance("inputs/day_02/example.txt", i)
            self.assertEqual(result, expected[i])

    def test_part_2(self):
        pass
