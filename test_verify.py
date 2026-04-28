import pytest

from to_implement import build_pyramid


@pytest.mark.parametrize(
    ("levels", "expected"),
    [
        (0, ""),
        (1, "*"),
        (2, " *\n***"),
        (3, "  *\n ***\n*****"),
    ],
)
def test_build_pyramid_known_values(levels: int, expected: str) -> None:
    result = build_pyramid(levels)
    assert result == expected, (
        f"Expected pyramid for levels={levels}:\n{expected!r}\n\nActual:\n{result!r}"
    )


@pytest.mark.parametrize("levels", [0, 1, 2, 3, 5, 10, 15])
def test_build_pyramid_properties(levels: int) -> None:
    result = build_pyramid(levels)
    if levels == 0:
        assert result == "", f"Expected empty string for levels=0, got: {result!r}"
        return

    # build expected pyramid string for comparison
    expected_lines = [
        (" " * (levels - i)) + ("*" * (2 * i - 1)) for i in range(1, levels + 1)
    ]
    expected = "\n".join(expected_lines)
    assert result == expected, (
        f"Expected pyramid for levels={levels}:\n{expected!r}\n\nActual:\n{result!r}"
    )


def test_build_pyramid_rejects_negative_length() -> None:
    with pytest.raises(ValueError):
        build_pyramid(-1)


@pytest.mark.parametrize("bad", [2.5, None, "3", [1]])
def test_build_pyramid_rejects_non_int(bad) -> None:
    with pytest.raises(TypeError):
        build_pyramid(bad)

