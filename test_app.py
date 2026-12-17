
import pytest
from app import add, subtract, multiply, divide, is_even


def test_add():
    assert add(10, 5) == 15


def test_subtract():
    assert subtract(10, 5) == 5


def test_multiply():
    assert multiply(4, 5) == 20


def test_divide():
    assert divide(20, 5) == 4


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)


def test_is_even():
    assert is_even(8) is True
