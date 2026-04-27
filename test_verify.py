import pytest

from to_implement import (
	fibonacci_iterative,
	fibonacci_sequence,
	is_fibonacci_number,
)


@pytest.mark.parametrize(
	("n", "expected"),
	[
		(0, 0),
		(1, 1),
		(2, 1),
		(3, 2),
		(4, 3),
		(5, 5),
		(6, 8),
		(10, 55),
	],
)
def test_fibonacci_iterative_known_values(n: int, expected: int) -> None:
	assert fibonacci_iterative(n) == expected


def test_fibonacci_iterative_rejects_negative_numbers() -> None:
	with pytest.raises(ValueError):
		fibonacci_iterative(-1)


@pytest.mark.parametrize(
	("length", "expected"),
	[
		(0, []),
		(1, [0]),
		(2, [0, 1]),
		(7, [0, 1, 1, 2, 3, 5, 8]),
	],
)
def test_fibonacci_sequence(length: int, expected: list[int]) -> None:
	assert fibonacci_sequence(length) == expected


def test_fibonacci_sequence_rejects_negative_length() -> None:
	with pytest.raises(ValueError):
		fibonacci_sequence(-2)


@pytest.mark.parametrize("value", [0, 1, 2, 3, 5, 8, 13, 21, 34])
def test_is_fibonacci_number_true(value: int) -> None:
	assert is_fibonacci_number(value) is True


@pytest.mark.parametrize("value", [-5, -1, 4, 6, 7, 9, 10, 22])
def test_is_fibonacci_number_false(value: int) -> None:
	assert is_fibonacci_number(value) is False

