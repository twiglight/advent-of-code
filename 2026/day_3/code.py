class Day3:
    def _load_file(self, name: str) -> str:
        with open(name, "r") as file:
            return file.read()


    def part_1(self) -> int:
        rows = self._load_file("./input").split("\n")

        squares = 0

        for ri, rv in enumerate(rows[:-1]):
            if rv.count("#") < 2:
                continue

            for ci, cv in enumerate(rv[:-1]):
                for next in range(ci+1, len(rv)):
                    if "." == rows[ri][next]:
                        continue

                    size = next - ci
                    square_bottom_row = ri + size

                    if square_bottom_row >= len(rows):
                        continue

                    if rows[ri][ci] == rows[ri][next] == rows[square_bottom_row][ci] == rows[square_bottom_row][next]:
                        squares += 1


        return squares

    def part_2(self) -> int:
        return 0


if __name__ == "__main__":
    day3 = Day3()
    print("Part 1 =", day3.part_1())
