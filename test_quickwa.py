import pytest
from quickwa import format_number

def test_format_number_valid():
    assert format_number("1234567890") == "+8801234567890"
    assert format_number("01234567890") == "+8801234567890"
    assert format_number("+8801234567890") == "+8801234567890"

def test_format_number_invalid():
    assert format_number("123") is None
    assert format_number("abcdefghij") is None
    assert format_number("123456789") is None
    assert format_number("0123456789") is None
