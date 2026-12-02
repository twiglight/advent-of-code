from code import Day1
import unittest
from unittest.mock import MagicMock


test_input ="L68\nL30\nR48\nL5\nR60\nL55\nL1\nL99\nR14\nL82"

class Day1Test(unittest.TestCase):
    def test_part1(self):
        test_data = [
            (test_input, 3),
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
            (test_input, 6)
        ]

        day1 = Day1()
        mock = MagicMock()
        day1._load_file = mock

        for data in test_data:
            mock.return_value = data[0]
            result = day1.part_2()
            self.assertEqual(result, data[1], f"Part 2: [{data[0]}] did not result in [{data[1]}], but in [{result}]")


if __name__ == "__main__":
    unittest.main()