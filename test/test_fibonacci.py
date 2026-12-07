
import pytest

from fibonacci import Fibonacci


def test_non_integer_input_raises_value_error():
    with pytest.raises(ValueError):
        Fibonacci("10")

def test_fibonacci_zero_returns_zero():
    result = list(Fibonacci(0))
    assert result == [0]
    
