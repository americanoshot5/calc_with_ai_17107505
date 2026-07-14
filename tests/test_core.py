import pytest

from calculator.core import add, subtract, multiply, divide, calculate


def test_add():
    assert add(3, 5) == 8
    assert add(-2, 2) == 0
    assert add(0.5, 0.5) == 1.0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(3, 5) == -2
    assert subtract(0, 0) == 0


def test_multiply():
    assert multiply(3, 5) == 15
    assert multiply(-3, 5) == -15
    assert multiply(0, 100) == 0


def test_divide():
    assert divide(6, 3) == 2
    assert divide(5, 2) == 2.5
    assert divide(-6, 3) == -2


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)


def test_calculate_add():
    assert calculate("+", 3, 5) == 8


def test_calculate_subtract():
    assert calculate("-", 5, 3) == 2


def test_calculate_multiply():
    assert calculate("*", 3, 5) == 15


def test_calculate_divide():
    assert calculate("/", 6, 3) == 2


def test_calculate_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        calculate("/", 5, 0)


@pytest.mark.parametrize("op", ["%", "^", "x", "", "add"])
def test_calculate_unknown_operator_raises(op):
    with pytest.raises(ValueError):
        calculate(op, 1, 2)
