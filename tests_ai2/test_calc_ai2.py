import pytest
from calc import letter_grade, gpa, scholarship, total_score


@pytest.mark.parametrize("score, expected", [
    (100, "A"),
    (90, "A"),
    (89.99, "B"),
    (80, "B"),
    (79.99, "C"),
    (70, "C"),
    (69.99, "D"),
    (60, "D"),
    (59.99, "F"),
    (0, "F"),
])
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        letter_grade(score)


def test_gpa_average():
    assert gpa([90, 80, 70, 60]) == 2.5


def test_gpa_single_score():
    assert gpa([95]) == 4.0


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        gpa([])


def test_scholarship_highest_level():
    assert scholarship(3.8, 15, False) == 100


def test_scholarship_violation():
    assert scholarship(4.0, 20, True) == 0


def test_scholarship_low_gpa():
    assert scholarship(2.5, 15, False) == 0


def test_total_score_valid():
    assert total_score(10, 40, 10, 10, 30) == 100


def test_total_score_zero():
    assert total_score(0, 0, 0, 0, 0) == 0


def test_total_score_invalid_lab():
    with pytest.raises(ValueError):
        total_score(5, 41, 5, 5, 20)
