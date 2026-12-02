class Day3:
    def _load_file(self, name: str) -> str:
        with open(name, "r") as file:
            return file.read()

    def part_1(self) -> int:
        banks = self._load_file("input").split("\n")

        total_joltage = 0

        for bank in banks:
            first = max(bank[:-1])
            second = max(bank[bank.index(first)+1:])

            total_joltage += (int(first) * 10) + int(second)

        return total_joltage

    def part_2(self) -> int:
        return -1


if __name__ == "__main__":
    day3 = Day3()
    print("Part 1 = ", day3.part_1())
