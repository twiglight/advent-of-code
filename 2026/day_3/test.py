from code import Day3
import unittest
from unittest.mock import MagicMock


class Day3Test(unittest.TestCase):
    def test_part1(self):
        test_data = [
            ("""#.#.#
.....
#.#.#
.....
#.#.#""", 5),
            ("""#####
#####
#####
#####
#####""", 30),
            ("""#..#
.##.
.##.
#..#""", 2),
            ("""#...#
.....
.....
.....
#...#""", 1),
        ]

        day3 = Day3()
        mock = MagicMock()
        day3._load_file = mock

        for data in test_data:
            mock.return_value = data[0]
            result = day3.part_1()
            self.assertEqual(result, data[1], f"Part 1: [{data[0]}] did not result in [{data[1]}], but in [{result}]")


if __name__ == "__main__":
    unittest.main()