from code import Day1
import unittest
from unittest.mock import MagicMock


test_input ="57\n57\n55\n57\n76\n78\n57\n45\n43\n78\n43\n76\n43\n78\n57\n45\n57\n76\n43\n43\n76"

class Day1Test(unittest.TestCase):
    def test_part1(self):
        test_data = [
            (test_input, 186276),
        ]

        day1 = Day1()
        mock = MagicMock()
        day1._load_file = mock

        for data in test_data:
            mock.return_value = data[0]
            result = day1.part_1()
            self.assertEqual(result, data[1], f"Part 1: [{data[0]}] did not result in [{data[1]}], but in [{result}]")

    def test_part2(self):
        test_data = [
            (test_input, 193050)
        ]

        day2 = Day1()
        mock = MagicMock()
        day2._load_file = mock

        for data in test_data:
            mock.return_value = data[0]
            result = day2.part_2()
            self.assertEqual(result, data[1], f"Part 2: [{data[0]}] did not result in [{data[1]}], but in [{result}]")


if __name__ == "__main__":
    unittest.main()