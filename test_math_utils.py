from math_utils import add, subtract, multiply, subtract_abs


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 0) == 0


def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(0, 100) == 0


def test_subtract_abs():
    assert subtract_abs(5, 3) == 2
    assert subtract_abs(3, 5) == 2
    assert subtract_abs(4, 4) == 0
    assert subtract_abs(-3, 5) == 8
    assert subtract_abs(5, -3) == 8


def test_subtract_abs_both_negative():
    assert subtract_abs(-5, -3) == 2
    assert subtract_abs(-3, -5) == 2
    assert subtract_abs(-7, -7) == 0


def test_subtract_abs_with_zero():
    assert subtract_abs(0, 0) == 0
    assert subtract_abs(0, 5) == 5
    assert subtract_abs(5, 0) == 5
    assert subtract_abs(0, -5) == 5
    assert subtract_abs(-5, 0) == 5


def test_subtract_abs_symmetry():
    cases = [(1, 2), (-4, 7), (10, -10), (0, 9), (-3, -8), (100, 1)]
    for a, b in cases:
        assert subtract_abs(a, b) == subtract_abs(b, a)


def test_subtract_abs_result_non_negative():
    cases = [(1, 2), (-4, 7), (10, -10), (0, 0), (-3, -8), (100, 1), (5, 5)]
    for a, b in cases:
        assert subtract_abs(a, b) >= 0


def test_subtract_abs_floats():
    assert subtract_abs(1.5, 0.5) == 1.0
    assert subtract_abs(0.5, 1.5) == 1.0
    assert subtract_abs(-2.5, 2.5) == 5.0
    assert subtract_abs(3.25, 3.25) == 0.0


def test_subtract_abs_float_precision():
    # 0.1 + 0.2 != 0.3 in IEEE-754; the diff should still be tiny
    result = subtract_abs(0.1 + 0.2, 0.3)
    assert result < 1e-9


def test_subtract_abs_large_numbers():
    assert subtract_abs(10**18, 1) == 10**18 - 1
    assert subtract_abs(-(10**18), 10**18) == 2 * 10**18


def test_subtract_abs_return_type():
    assert isinstance(subtract_abs(3, 5), int)
    assert isinstance(subtract_abs(3.0, 5), float)
    assert isinstance(subtract_abs(3, 5.0), float)


def test_subtract_abs_booleans():
    # bool is a subclass of int in Python; treated as 0/1
    assert subtract_abs(True, False) == 1
    assert subtract_abs(False, True) == 1
    assert subtract_abs(True, True) == 0
