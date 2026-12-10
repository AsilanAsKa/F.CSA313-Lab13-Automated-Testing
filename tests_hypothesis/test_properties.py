
import pytest
from hypothesis import given, strategies as st

from calc import letter_grade, gpa, scholarship, total_score


# 1. Дүнгийн үнэлгээ A-F олонлогт байх
@given(st.floats(min_value=0, max_value=100,
                 allow_nan=False, allow_infinity=False))
def test_letter_grade_output_set(score):
    assert letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. 0-100 хязгаараас гадуур оноо ValueError үүсгэх
@given(st.one_of(
    st.integers(max_value=-1),
    st.integers(min_value=101)
))
def test_letter_grade_invalid_input(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# 3. Голч үргэлж 0-4 хооронд байх
@given(st.lists(
    st.floats(min_value=0, max_value=100,
              allow_nan=False, allow_infinity=False),
    min_size=1, max_size=20
))
def test_gpa_range(scores):
    result = gpa(scores)
    assert 0 <= result <= 4


# 4. Хоосон жагсаалтад ValueError үүсэх
def test_gpa_empty_list():
    with pytest.raises(ValueError):
        gpa([])


# 5. Зөрчилтэй бол тэтгэлэг үргэлж 0 байх
@given(
    gpa_val=st.floats(min_value=0, max_value=4,
                      allow_nan=False, allow_infinity=False),
    credits=st.integers(min_value=0, max_value=100)
)
def test_scholarship_violation(gpa_val, credits):
    assert scholarship(gpa_val, credits, True) == 0


# 6. Тэтгэлгийн хэмжээ зөвшөөрөгдсөн утгуудын нэг байх
@given(
    gpa_val=st.floats(min_value=0, max_value=4,
                      allow_nan=False, allow_infinity=False),
    credits=st.integers(min_value=0, max_value=100),
    violation=st.booleans()
)
def test_scholarship_output_set(gpa_val, credits, violation):
    assert scholarship(gpa_val, credits, violation) in {0, 50, 70, 100}


# 7. Зөв оролттой нийт оноо нийлбэртэй тэнцүү, 0-100 хооронд байх
@given(
    att=st.integers(0, 10),
    lab=st.integers(0, 40),
    quiz1=st.integers(0, 10),
    quiz2=st.integers(0, 10),
    exam=st.integers(0, 30)
)
def test_total_score_valid_range(att, lab, quiz1, quiz2, exam):
    result = total_score(att, lab, quiz1, quiz2, exam)
    assert result == att + lab + quiz1 + quiz2 + exam
    assert 0 <= result <= 100


# 8. Өргөн оролтын мужид зөвшөөрөгдөөгүй утгуудыг шалгах
@pytest.mark.xfail(
    strict=True,
    reason="Intentional hidden bug: lab=41 is not rejected"
)
@given(
    att=st.integers(min_value=-5, max_value=15),
    lab=st.integers(min_value=-5, max_value=60),
    quiz1=st.integers(min_value=-5, max_value=15),
    quiz2=st.integers(min_value=-5, max_value=15),
    exam=st.integers(min_value=-5, max_value=35)
)
def test_total_score_rejects_invalid_inputs(att, lab, quiz1, quiz2, exam):
    valid = (
        0 <= att <= 10
        and 0 <= lab <= 40
        and 0 <= quiz1 <= 10
        and 0 <= quiz2 <= 10
        and 0 <= exam <= 30
    )

    if valid:
        result = total_score(att, lab, quiz1, quiz2, exam)
        assert result == att + lab + quiz1 + quiz2 + exam
    else:
        with pytest.raises(ValueError):
            total_score(att, lab, quiz1, quiz2, exam)

# 9. GPA нь жагсаалтын дарааллаас хамаарахгүй (Metamorphic property)
@given(
    scores=st.lists(
        st.floats(min_value=0, max_value=100,
                  allow_nan=False, allow_infinity=False),
        min_size=1,
        max_size=20
    )
)
def test_gpa_order_independent(scores):
    assert gpa(scores) == gpa(list(reversed(scores)))