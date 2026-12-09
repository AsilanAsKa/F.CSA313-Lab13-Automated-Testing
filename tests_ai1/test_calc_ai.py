
import pytest

from calc import letter_grade, gpa, scholarship, total_score


def test_letter_grade_boundaries():
    assert letter_grade(90) == "A"
    assert letter_grade(80) == "B"
    assert letter_grade(70) == "C"
    assert letter_grade(60) == "D"
    assert letter_grade(59.99) == "F"


def test_letter_grade_invalid_values():
    with pytest.raises(ValueError):
        letter_grade(-1)

    with pytest.raises(ValueError):
        letter_grade(101)


def test_gpa_calculation():
    assert gpa([95, 85, 75, 65, 50]) == 2.0


def test_gpa_empty_input():
    with pytest.raises(ValueError):
        gpa([])


def test_scholarship_violation():
    assert scholarship(4.0, 20, True) == 0


def test_scholarship_levels():
    assert scholarship(3.8, 15, False) == 100
    assert scholarship(3.4, 12, False) == 70
    assert scholarship(3.0, 10, False) == 50
    assert scholarship(2.9, 10, False) == 0


def test_total_score_maximum():
    assert total_score(10, 40, 10, 10, 30) == 100


def test_total_score_minimum():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_lab_above_limit():
    with pytest.raises(ValueError):
        total_score(0, 41, 0, 0, 0)
