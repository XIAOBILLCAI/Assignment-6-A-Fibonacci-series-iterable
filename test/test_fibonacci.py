
import pytest

from fibonacci import Fibonacci


def test_non_integer_input_raises_value_error():
    with pytest.raises(ValueError):
        Fibonacci("10")


def test_fibonacci_zero_returns_zero():
    result = list(Fibonacci(0))
    assert result == [0]


def test_fibonacci_one_returns_zero_and_one():
    result = list(Fibonacci(1))
    assert result == [0, 1]


def test_fibonacci_two_returns_zero_one_one():
    result = list(Fibonacci(2))
    assert result == [0, 1, 1]


def test_fibonacci_four_returns_sequence():
    result = list(Fibonacci(4))
    assert result == [0, 1, 1, 2, 3]


def test_fibonacci_ten_returns_sequence():
    result = list(Fibonacci(10))
    assert result == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]


def test_negative_input_returns_empty_list():
    result = list(Fibonacci(-1))
    assert result == []
