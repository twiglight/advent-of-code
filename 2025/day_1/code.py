class Day1:
    def _load_file(self, name: str) -> str:
        with open(name, "r") as file:
            return file.read()

    def part_1(self) -> int:
        file_input = self._load_file("./input")
        instructions = file_input.split("\n")

        position = 50
        password = 0

        for instruction in instructions:
            value = int(instruction[1:]) % 100

            if instruction.startswith("L"):
                value = -value

            position += value

            if position > 99:
                position = position % 100
            elif position < 0:
                position = 100 + position

            if position == 0:
                password += 1

        return password

    def part_2(self) -> int:
        file_input = self._load_file("./input")
        instructions = file_input.split("\n")

        position = 50
        password = 0

        for instruction in instructions:
            value = int(instruction[1:])

            if value % 100 < value:
                password += (value - (value % 100)) / 100

            value = value % 100

            if instruction.startswith("L"):
                value = -value

            prev_position = position
            position += value

            if position == 0:
                password += 1
            elif position > 99:
                password += 1
                position = position % 100
            elif position < 0:
                position = 100 + position
                if prev_position != 0:
                    password += 1

        return password


if __name__ == "__main__":
    day1 = Day1()
    print("Part 1 = ", day1.part_1())
    print("Part 2 = ", day1.part_2())