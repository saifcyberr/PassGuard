
from passguard import (
    check_length,
    check_lowercase,
    check_uppercase,
    check_digits,
    check_symbols,
    calculate_entropy,
    is_common_password,
    has_year_pattern,
    has_repeated_characters,
    has_keyboard_sequence,
    calculate_score,
)


def test_length():
    assert check_length("CyberSecurity123!") is True


def test_lowercase():
    assert check_lowercase("hello") is True


def test_uppercase():
    assert check_uppercase("HELLO") is True


def test_digits():
    assert check_digits("hello123") is True


def test_symbols():
    assert check_symbols("hello!") is True


def test_entropy():
    assert calculate_entropy("abc123") > 0


def test_common_password():
    assert is_common_password("password123") is True


def test_year_pattern():
    assert has_year_pattern("Password2024!") is True


def test_repeated_characters():
    assert has_repeated_characters("helloooo") is True


def test_keyboard_sequence():
    assert has_keyboard_sequence("qwerty123") is True


def test_score_with_patterns():
    assert calculate_score("Password2024!") == 3
