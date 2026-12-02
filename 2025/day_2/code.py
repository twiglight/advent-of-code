from functools import reduce
import operator

class Day2:
    def _load_file(self, name: str) -> str:
        with open(name, "r") as file:
            return file.read()

    def part_1(self) -> int:
        id_ranges = self._load_file("input").split(",")

        invalid_ids_sum = 0

        for id_range in id_ranges:
            ids = id_range.split("-")

            start = int(ids[0])
            end = int(ids[1])

            for id in range(start, end+1):
                str_id = str(id)

                if len(str_id) % 2 == 0:
                    part = str_id[:int(len(str_id) / 2)]
                    if (part + part) == str_id:
                        invalid_ids_sum += id

        return invalid_ids_sum

    def part_2(self) -> int:
        id_ranges = self._load_file("input").split(",")

        invalid_ids_sum = 0

        for id_range in id_ranges:
            ids = id_range.split("-")

            start = int(ids[0])
            end = int(ids[1])

            for id in range(start, end+1):
                str_id = str(id)

                middle = int(len(str_id) / 2)

                for substr_end_index in range(1, middle+1):
                    part = str_id[:substr_end_index]
                    count = str_id.count(part)

                    if count * len(part) == len(str_id):
                        invalid_ids_sum += id
                        break

        return invalid_ids_sum


if __name__ == "__main__":
    day2 = Day2()
    print("Part 1 = ", day2.part_1())
    print("Part 2 = ", day2.part_2())