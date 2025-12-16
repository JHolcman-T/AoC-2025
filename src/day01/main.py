import enum
from pathlib import Path
from typing import Literal, NamedTuple, overload

input_data = """L68
L30
R48
L5
R60
L55
L1
L99
R14
L82"""


class Direction(enum.StrEnum):
    LEFT = "L"
    RIGHT = "R"


class Rotation(NamedTuple):
    direction: Direction
    num_steps: int


def parse_input(input_str: str):
    splitted = input_str.splitlines()
    splitted = [Rotation(Direction(line[0]), int(line[1:])) for line in splitted]
    return splitted


@overload
def calculate_new_position(
    current: int,
    rotation: Rotation,
    min_num: int,
    max_num: int,
    add_hits: Literal[False] = ...,
) -> int: ...


@overload
def calculate_new_position(
    current: int,
    rotation: Rotation,
    min_num: int,
    max_num: int,
    add_hits: Literal[True],
) -> tuple[int, int]: ...


def calculate_new_position(
    current: int, rotation: Rotation, min_num: int, max_num: int, add_hits: bool = False
) -> tuple[int, int] | int:
    hits = 0

    full_range = max_num - min_num + 1
    full_rotations = rotation.num_steps // full_range
    hits += full_rotations
    steps_remaining = rotation.num_steps % full_range
    stared_with = current

    if steps_remaining != 0:
        if rotation.direction == Direction.LEFT:
            current -= steps_remaining
            if current == min_num or (stared_with != min_num and current < min_num):
                hits += 1
            if current < min_num:
                current = max_num - (min_num - current - 1)
        elif rotation.direction == Direction.RIGHT:
            current += steps_remaining
            if current > max_num:
                hits += 1
            if current > max_num:
                current = min_num + (current - max_num - 1)
        else:
            raise ValueError("Invalid direction")

    if add_hits:
        return current, hits
    return current


def part_1(rotations: list[Rotation]) -> int:
    current_value = 50
    min_num = 0
    max_num = 99

    result = 0

    for rotation in rotations:
        current_value = calculate_new_position(
            current_value, rotation, min_num, max_num
        )
        if current_value == 0:
            result += 1

    return result


def part_2(rotations: list[Rotation]) -> int:
    current_value = 50
    min_num = 0
    max_num = 99

    result = 0

    for rotation in rotations:
        current_value, hits = calculate_new_position(
            current_value, rotation, min_num, max_num, add_hits=True
        )
        result += hits

    return result


def main():
    data_path = Path(__file__).parent.joinpath("local_input.txt").resolve()

    with data_path.open("r", encoding="utf-8") as file:
        real_data = file.read()

    rotations = parse_input(real_data)

    part_1_result = part_1(rotations)
    print(f"Result for part 1: {part_1_result}")

    part_2_result = part_2(rotations)
    print(f"Result for part 2: {part_2_result}")


if __name__ == "__main__":
    main()
