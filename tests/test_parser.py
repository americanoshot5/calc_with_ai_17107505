import pytest

from calculator.parser import parse_expression


@pytest.mark.parametrize(
    "text, expected",
    [
        ("3 + 5", {"op": "+", "a": 3.0, "b": 5.0}),
        ("10 - 4", {"op": "-", "a": 10.0, "b": 4.0}),
        ("2 * 3", {"op": "*", "a": 2.0, "b": 3.0}),
        ("8 / 2", {"op": "/", "a": 8.0, "b": 2.0}),
        ("-3 + 5", {"op": "+", "a": -3.0, "b": 5.0}),
        ("3.5 + 5.25", {"op": "+", "a": 3.5, "b": 5.25}),
    ],
)
def test_parse_expression_valid(text, expected):
    assert parse_expression(text) == expected


@pytest.mark.parametrize(
    "text",
    [
        "3 +",
        "3",
        "3 + 5 + 5",
        "",
        "3 + 5 extra",
    ],
)
def test_parse_expression_wrong_token_count_raises(text):
    with pytest.raises(ValueError):
        parse_expression(text)


@pytest.mark.parametrize(
    "text",
    [
        "3 % 5",
        "3 ^ 5",
        "3 x 5",
        "3 add 5",
    ],
)
def test_parse_expression_unknown_operator_raises(text):
    with pytest.raises(ValueError):
        parse_expression(text)


@pytest.mark.parametrize(
    "text",
    [
        "a + 5",
        "3 + b",
        "three + five",
        "3 + 5abc",
    ],
)
def test_parse_expression_invalid_number_raises(text):
    with pytest.raises(ValueError):
        parse_expression(text)
