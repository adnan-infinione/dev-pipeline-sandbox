import pytest

from math_utils import add, subtract, multiply, modulo


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 0) == 0


def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(0, 100) == 0


def test_modulo():
    assert modulo(10, 3) == 1
    assert modulo(0, 5) == 0
    assert modulo(-7, 3) == 2
    with pytest.raises(ValueError, match="modulo by zero"):
        modulo(1, 0)


def test_modulo_exact_divisor():
    assert modulo(9, 3) == 0
    assert modulo(100, 10) == 0


def test_modulo_by_one():
    assert modulo(7, 1) == 0
    assert modulo(-42, 1) == 0
    assert modulo(0, 1) == 0


def test_modulo_self():
    assert modulo(5, 5) == 0
    assert modulo(-5, -5) == 0


def test_modulo_negative_divisor():
    # Python semantics: result has the sign of the divisor.
    assert modulo(7, -3) == -2
    assert modulo(-7, -3) == -1


def test_modulo_larger_dividend():
    assert modulo(12345, 100) == 45
    assert modulo(2**31, 7) == (2**31) % 7


def test_modulo_floats():
    assert modulo(5.5, 2) == pytest.approx(1.5)
    assert modulo(10.0, 3.0) == pytest.approx(1.0)


def test_modulo_zero_dividend_zero_divisor_still_raises():
    with pytest.raises(ValueError, match="modulo by zero"):
        modulo(0, 0)


def test_modulo_float_zero_raises():
    # 0.0 == 0 is True, so float zero should also be rejected.
    with pytest.raises(ValueError, match="modulo by zero"):
        modulo(5.0, 0.0)


def test_modulo_negative_zero_dividend():
    with pytest.raises(ValueError, match="modulo by zero"):
        modulo(-3, 0)


@pytest.mark.parametrize(
    "a, b",
    [
        (10, 3),
        (-10, 3),
        (10, -3),
        (-10, -3),
        (1, 7),
        (123456, 789),
        (-123456, 789),
    ],
)
def test_modulo_identity_invariant(a, b):
    # Core invariant: a == (a // b) * b + (a % b)
    r = modulo(a, b)
    assert (a // b) * b + r == a


def test_modulo_result_sign_matches_divisor():
    # Python's modulo always yields a result with the same sign as the divisor
    # (or zero). Verify the helper preserves that.
    assert modulo(7, 3) >= 0
    assert modulo(-7, 3) >= 0
    assert modulo(7, -3) <= 0
    assert modulo(-7, -3) <= 0
