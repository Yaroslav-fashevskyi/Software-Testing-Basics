import pytest

from math_operations import add, multiply, divide, power, square_root, factorial, is_float
from string_operations import capitalize_name, contains_substring, is_palindrome


def test_add():
    assert add(2, 3) == 5


def test_multiply():
    assert multiply(4, 5) == 20


def test_divide_result():
    assert divide(10, 2) == 5


def test_divide_by_zero_error():
    with pytest.raises(ValueError):
        divide(10, 0)


def test_power():
    assert power(2, 3) == 8


def test_square_root_result():
    assert square_root(16) == 4


def test_square_root_negative_error():
    with pytest.raises(ValueError):
        square_root(-9)


def test_factorial_result():
    assert factorial(5) == 120


def test_factorial_negative_error():
    with pytest.raises(ValueError):
        factorial(-3)


def test_is_float_true():
    assert is_float(3.14) is True


def test_is_float_false():
    assert is_float(5) is False


def test_capitalize_name():
    assert capitalize_name("yaroslav fashevskyi") == "Yaroslav Fashevskyi"


def test_contains_substring_true():
    assert contains_substring("Hello world", "world") is True


def test_contains_substring_false():
    assert contains_substring("Hello world", "python") is False


def test_is_palindrome_true():
    assert is_palindrome("level") is True


def test_is_palindrome_false():
    assert is_palindrome("hello") is False