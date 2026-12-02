from code import Day2
import unittest
from unittest.mock import MagicMock


test_input ="11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"

class Day2Test(unittest.TestCase):
    def test_part1(self):
        test_data = [
            (test_input, 1227775554),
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
            ("11-22", 33),
            ("95-115", 210),
            ("998-1012", 2009.),
            ("1188511880-1188511890", 1188511885),
            ("222220-222224", 222222),
            ("1698522-1698528", 0),
            ("446443-446449", 446446),
            ("38593856-38593862", 38593859),
            ("565653-565659", 565656),
            ("824824821-824824827", 824824824),
            ("2121212118-2121212124", 2121212121),
            (test_input, 4174379265),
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