import unittest

from advent_of_code_2026.day_09.part_1 import get_total_print_time
from advent_of_code_2026.day_09.part_2 import get_total_connected_print_time


class TestPartsDay09(unittest.TestCase):
    def test_part_1(self):
        expected = [290521, 50104, 1853455]
        for i in range(len(expected)):
            result: int = get_total_print_time("inputs/day_09/example.txt", i)
            self.assertEqual(result, expected[i])

    def test_part_2(self):
        expected = [662985, 50104, 2663193]
        for i in range(len(expected)):
            result: int = get_total_connected_print_time("inputs/day_09/example.txt", i)
            self.assertEqual(result, expected[i])
