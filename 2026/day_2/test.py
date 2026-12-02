from code import Day2
import unittest
from unittest.mock import MagicMock


class Day2Test(unittest.TestCase):
    def test_part1(self):
        test_data = [
            ("obbvb", 16),
            ("roygbv", 11),
            ("vbgyor", 30),
            ("vvvvvv", 35),
        ]

        day2 = Day2()
        mock = MagicMock()
        day2._load_file = mock

        for data in test_data:
            mock.return_value = data[0]
            result = day2.part_1()
            self.assertEqual(result, data[1], f"Part 1: [{data[0]}] did not result in [{data[1]}], but in [{result}]")

    def test_part2(self):
        test_data = [
            ("rybryb", 32),
            ("vrvbvg", 33),
            ("groovyyoyo", 55),
            ("roygbvroygbvroygbv", 103),
        ]

        day2 = Day2()
        mock = MagicMock()
        day2._load_file = mock

        for data in test_data:
            mock.return_value = data[0]
            result = day2.part_2()
            self.assertEqual(result, data[1], f"Part 2: [{data[0]}] did not result in [{data[1]}], but in [{result}]")


if __name__ == "__main__":
    unittest.main()