pattern = "roygbv"

class Day2:
    def _load_file(self, name: str) -> str:
        with open(name, "r") as file:
            return file.read()

    def _walk(self, input: str) -> int:
        total_distance = 0
        current_position = 0

        for instruction in input:
            go_to = pattern.index(instruction)

            if go_to == current_position:
                steps = len(pattern)
            elif go_to > current_position:
                steps = go_to - current_position
            else:
                steps = len(pattern) - abs(go_to - current_position)

            current_position = go_to
            total_distance += steps

        return total_distance

    def part_1(self) -> int:
        instructions = self._load_file("./input")
        return self._walk(instructions)

    def part_2(self) -> int:
        instructions = self._load_file("./input")
        instructions = "".join(sorted(instructions, key=lambda instruction: "rvbgyo".index(instruction)))
        return self._walk(instructions)


if __name__ == "__main__":
    day2 = Day2()
    print("Part 1 =", day2.part_1())
    print("Part 2 =", day2.part_2())