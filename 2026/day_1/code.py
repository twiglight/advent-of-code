from collections import Counter
from functools import reduce
import operator

class Day1:
    def _load_file(self, name: str) -> str:
        with open(name, "r") as file:
            return file.read()

    def part_1(self) -> int:
        file_input = self._load_file("./input")
        counts = Counter(file_input.split("\n"))

        return reduce(operator.mul, [int(elem[0]) for elem in counts.most_common(3)])

    def part_2(self) -> int:
        file_input = self._load_file("./input")
        counts = Counter(file_input.split("\n"))

        return reduce(operator.mul, [int(elem[0]) for elem in counts.most_common()[-3:]])


if __name__ == "__main__":
    day1 = Day1()
    print("Part 1 = ", day1.part_1())
    print("Part 2 = ", day1.part_2())