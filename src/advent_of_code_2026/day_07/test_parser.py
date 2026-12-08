import unittest

from advent_of_code_2026.day_07.parser import (
    Absolute,
    Between,
    Location,
    Relative,
    parse_file,
)


class TestParser(unittest.TestCase):
    def test_parser(self):
        result: dict[str, list[Location]] = parse_file("inputs/day_07/example.txt")
        self.assertEqual(result["A"].pop(), Absolute(x=10606, y=13707))
        self.assertEqual(result["B"].pop(), Relative(x=+17, y=-161, origin="A"))
        self.assertEqual(result["C"].pop(), Relative(x=-91, y=+60, origin="D"))
        self.assertEqual(result["E"][0], Absolute(x=10379, y=13888))
        self.assertEqual(result["E"][1], Relative(x=+22, y=+13, origin="G"))
        self.assertEqual(result["G"].pop(), Relative(x=+0, y=-0, origin="H"))
        self.assertEqual(result["SHOVEL"].pop(), Between(origin="F", other_origin="C"))
        self.assertEqual(result["F"].pop(), Absolute(x=9960, y=13817))
        self.assertEqual(result["D"].pop(), Between(origin="E", other_origin="B"))
