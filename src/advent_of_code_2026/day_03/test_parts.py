import unittest

from advent_of_code_2026.day_03.part_1 import count_squares


class TestParts(unittest.TestCase):
    def test_part_1(self):
        expected = [1]*4 + [2]*4 + [5, 30]
        for i in range(len(expected)):
            result: int = count_squares("inputs/day_03/example.txt", i)
            self.assertEqual(result, expected[i])

    def test_part_2(self):
        pass
