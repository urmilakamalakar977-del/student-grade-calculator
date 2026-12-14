
import pytest

from calculator import (
    calculate_total,
    calculate_percentage,
    calculate_grade,
    check_result
)


def test_calculate_total():
    assert calculate_total([80, 90, 70, 85, 75]) == 400


def test_calculate_percentage():
    assert calculate_percentage([80, 90, 70, 85, 75]) == 80


def test_grade_A():
    assert calculate_grade(95) == "A"


def test_grade_B():
    assert calculate_grade(80) == "B"


def test_grade_C():
    assert calculate_grade(65) == "C"


def test_grade_D():
    assert calculate_grade(45) == "D"


def test_grade_F():
    assert calculate_grade(30) == "F"


def test_student_pass():
    assert check_result([80, 90, 70, 85, 75]) == "Pass"


def test_student_fail():
    assert check_result([80, 90, 30, 85, 75]) == "Fail"


def test_invalid_marks():
    with pytest.raises(ValueError):
        calculate_percentage([80, 90, 110, 85, 75])


def test_less_than_five_subjects():
    with pytest.raises(ValueError):
        calculate_percentage([80, 90, 70])


def test_negative_marks():
    with pytest.raises(ValueError):
        calculate_percentage([80, 90, -10, 85, 75])
