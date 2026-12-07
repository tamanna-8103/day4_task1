import pytest
from app import add, divide, is_even, validate_email, get_grade

def test_add_positive():
    assert add(2, 3) == 5
def test_add_negative():
    assert add(-2, -3) == -5
def test_add_float():
    assert add(2.5, 2.5) == 5.0
def test_add_zero():
    assert add(0, 5) == 5
def test_add_invalid_type():
    with pytest.raises(TypeError):
        add("2", 3)

def test_divide_normal():
    assert divide(10, 2) == 5
def test_divide_float_result():
    assert divide(7, 2) == 3.5
def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
def test_divide_invalid():
    with pytest.raises(TypeError):
        divide("10", 2)

def test_is_even_true():
    assert is_even(4) is True
def test_is_even_false():
    assert is_even(3) is False
def test_is_even_zero():
    assert is_even(0) is True
def test_is_even_negative():
    assert is_even(-2) is True
def test_is_even_invalid():
    with pytest.raises(TypeError):
        is_even(2.5)

def test_email_valid():
    assert validate_email("tamanna@gmail.com") is True
def test_email_no_at():
    assert validate_email("tamanna.gmail.com") is False
def test_email_no_dot():
    assert validate_email("tamanna@gmailcom") is False
def test_email_empty():
    assert validate_email("") is False
def test_email_none():
    assert validate_email(None) is False
def test_email_startswith_at():
    assert validate_email("@gmail.com") is False

def test_grade_A():
    assert get_grade(95) == "A"
def test_grade_B():
    assert get_grade(80) == "B"
def test_grade_C():
    assert get_grade(60) == "C"
def test_grade_F():
    assert get_grade(20) == "F"
def test_grade_boundary_90():
    assert get_grade(90) == "A"
def test_grade_boundary_75():
    assert get_grade(75) == "B"
def test_grade_boundary_50():
    assert get_grade(50) == "C"
def test_grade_invalid_high():
    with pytest.raises(ValueError):
        get_grade(101)
def test_grade_invalid_low():
    with pytest.raises(ValueError):
        get_grade(-5)
def test_grade_invalid_type():
    with pytest.raises(TypeError):
        get_grade("90")