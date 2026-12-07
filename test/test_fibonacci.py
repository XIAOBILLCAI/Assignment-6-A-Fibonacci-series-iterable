
"""Test the Fibonacci iterable."""

import pytest

from fibonacci import Fibonacci


def test_non_integer_input_raises_value_error():
    """Test that non-integer input raises ValueError."""
    with pytest.raises(ValueError):
        Fibonacci("10")


def test_fibonacci_zero_returns_zero():
    """Test that Fibonacci(0) returns [0]."""
    result = list(Fibonacci(0))
    assert result == [0]


def test_fibonacci_one_returns_zero_and_one():
    """Test that Fibonacci(1) returns [0, 1]."""
    result = list(Fibonacci(1))
    assert result == [0, 1]


def test_fibonacci_two_returns_zero_one_one():
    """Test that Fibonacci(2) returns [0, 1, 1]."""
    result = list(Fibonacci(2))
    assert result == [0, 1, 1]


def test_fibonacci_four_returns_sequence():
    """Test that Fibonacci(4) returns [0, 1, 1, 2, 3]."""
    result = list(Fibonacci(4))
    assert result == [0, 1, 1, 2, 3]


def test_fibonacci_ten_returns_sequence():
    """Test that Fibonacci(10) returns the correct sequence."""
    result = list(Fibonacci(10))
    assert result == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]


def test_negative_input_returns_empty_list():
    """Test that a negative index returns an empty list."""
    result = list(Fibonacci(-1))
    assert not result
