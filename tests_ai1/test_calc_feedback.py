import pytest
from calc import scholarship, total_score


@pytest.mark.parametrize("gpa_val, credits", [
    (-1, 15),
    (5, 15),
    (3.5, -1),
])
def test_scholarship_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


@pytest.mark.parametrize("att", [-1, 11])
def test_total_score_invalid_attendance(att):
    with pytest.raises(ValueError):
        total_score(att, 20, 5, 5, 20)


def test_total_score_negative_lab():
    with pytest.raises(ValueError):
        total_score(5, -1, 5, 5, 20)


@pytest.mark.parametrize("quiz1, quiz2", [
    (-1, 5),
    (5, 11),
])
def test_total_score_invalid_quiz(quiz1, quiz2):
    with pytest.raises(ValueError):
        total_score(5, 20, quiz1, quiz2, 20)


@pytest.mark.parametrize("exam", [-1, 31])
def test_total_score_invalid_exam(exam):
    with pytest.raises(ValueError):
        total_score(5, 20, 5, 5, exam)
