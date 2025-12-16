import pytest

from src.day01.main import (
    Direction,
    Rotation,
    calculate_new_position,
    parse_input,
    part_1,
    part_2,
)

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


def test_parse_inputs():
    parsed = parse_input(input_data)

    assert len(parsed) == 10
    expected = [
        Rotation(direction=Direction.LEFT, num_steps=68),
        Rotation(direction=Direction.LEFT, num_steps=30),
        Rotation(direction=Direction.RIGHT, num_steps=48),
        Rotation(direction=Direction.LEFT, num_steps=5),
        Rotation(direction=Direction.RIGHT, num_steps=60),
        Rotation(direction=Direction.LEFT, num_steps=55),
        Rotation(direction=Direction.LEFT, num_steps=1),
        Rotation(direction=Direction.LEFT, num_steps=99),
        Rotation(direction=Direction.RIGHT, num_steps=14),
        Rotation(direction=Direction.LEFT, num_steps=82),
    ]
    assert parsed == expected


def test_calculate_new_position():
    assert calculate_new_position(50, Rotation(Direction.LEFT, 68), 0, 99) == 82
    assert calculate_new_position(82, Rotation(Direction.LEFT, 30), 0, 99) == 52
    assert calculate_new_position(52, Rotation(Direction.RIGHT, 48), 0, 99) == 0
    assert calculate_new_position(0, Rotation(Direction.LEFT, 5), 0, 99) == 95
    assert calculate_new_position(95, Rotation(Direction.RIGHT, 60), 0, 99) == 55
    assert calculate_new_position(55, Rotation(Direction.LEFT, 55), 0, 99) == 0
    assert calculate_new_position(0, Rotation(Direction.LEFT, 1), 0, 99) == 99


def test_calculate_new_position_with_hits():
    assert calculate_new_position(
        0, Rotation(Direction.LEFT, 100), 0, 99, add_hits=True
    ) == (0, 1)
    assert calculate_new_position(
        0, Rotation(Direction.LEFT, 200), 0, 99, add_hits=True
    ) == (0, 2)
    assert calculate_new_position(
        0, Rotation(Direction.LEFT, 300), 0, 99, add_hits=True
    ) == (0, 3)
    assert calculate_new_position(
        0, Rotation(Direction.LEFT, 400), 0, 99, add_hits=True
    ) == (0, 4)
    assert calculate_new_position(
        99, Rotation(Direction.LEFT, 400), 0, 99, add_hits=True
    ) == (99, 4)
    assert calculate_new_position(
        99, Rotation(Direction.LEFT, 350), 0, 99, add_hits=True
    ) == (49, 3)
    assert calculate_new_position(
        99, Rotation(Direction.RIGHT, 350), 0, 99, add_hits=True
    ) == (49, 4)


def test_part_1():
    parsed = parse_input(input_data)
    result = part_1(parsed)
    assert result == 3


def test_part_2():
    parsed = parse_input(input_data)
    result = part_2(parsed)
    assert result == 6
