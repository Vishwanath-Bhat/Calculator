import pytest
from calculator import add, subtract, multiply, divide

# ✅ Positive Test Cases
def test_add_positive():
    assert add(3, 2) == 5

def test_subtract_positive():
    assert subtract(10, 4) == 6

def test_multiply_positive():
    assert multiply(3, 5) == 15

def test_divide_positive():
    assert divide(10, 2) == 5


# ❌ Negative Test Cases
def test_add_negative():
    assert add(-1, -1) == -2

def test_subtract_negative():
    assert subtract(-5, -3) == -2

def test_multiply_negative():
    assert multiply(-2, 3) == -6

def test_divide_negative():
    assert divide(-10, 2) == -5


# 🚨 Edge Case Test
def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
