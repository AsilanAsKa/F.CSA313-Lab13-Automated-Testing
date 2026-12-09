#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores={-1})


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=set())


@pytest.mark.xfail(strict=True)
def test_2():
    calc_.gpa(scores={"B": -1681.43, "B": 3})


def test_3():
    var_0 = bool
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1681.43, credits=var_0, has_violation=var_0)


def test_4():
    var_7 = calc_.letter_grade(score=True)
    assert var_7 == "F"


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"s\xd9\xdd\xf9")


def test_6():
    var_69 = calc_.scholarship(gpa_val=3, credits=False, has_violation=None)
    assert var_69 == 50


def test_7():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=100,
            credits={"A": -1182, "B": "sjg:Ld"},
            has_violation=complex(125.158, -1959.874),
        )


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b" <\x8b\x11\xda")


def test_9():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"P*\xb4\xa14e]U\x10\xe1\xb6>\xc7")


def test_10():
    var_18 = tuple
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-136,
            lab=(-3214, -1865.15),
            quiz1=complex(-226.5615, 578.60673),
            quiz2=var_18,
            exam=var_18,
        )


def test_11():
    var_62 = 1
    var_63 = calc_.total_score(att=var_62, lab=3, quiz1=1, quiz2=True, exam=var_62)
    assert var_63 == 7


@pytest.mark.xfail(strict=True)
def test_12():
    var_6 = calc_.gpa(scores={False, True, True})
    assert var_6 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_21 = lambda *args, **kwargs: False
    calc_.total_score(
        att=(-2080,),
        lab=var_21,
        quiz1=b"n\xea\xec\xf5\xdf\xd0\x99\xde\xb3\x85S\x19@\xbf",
        quiz2=var_21,
        exam=var_21,
    )


def test_13():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=[])
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_0,
            quiz1=complex(-758.7936, -1646.212),
            quiz2=None,
            exam=var_0,
        )


def test_14():
    var_21 = str
    var_22 = calc_.scholarship(gpa_val=3.8, credits=1275.56, has_violation=var_21)
    assert var_22 == 0


def test_15():
    var_15 = 1387.958028542377
    var_19 = set
    var_20 = calc_.scholarship(gpa_val=False, credits=var_15, has_violation=var_19)
    assert var_20 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_20, credits=-2831.62, has_violation={})


def test_16():
    var_21 = {}
    var_31 = calc_.scholarship(gpa_val=3.8, credits=1275.56, has_violation=var_21)
    assert var_31 == 100


def test_17():
    var_21 = {}
    var_27 = calc_.scholarship(gpa_val=3.8, credits=1275.56, has_violation=var_21)
    assert var_27 == 100
    var_29 = calc_.letter_grade(score=var_27)
    assert var_29 == "A"


def test_18():
    var_21 = {"Лаб 0-40 хооронд": -502.6479166641373, "B": 1431}
    var_57 = calc_.scholarship(gpa_val=3.8, credits=1275.56, has_violation=var_21)
    assert var_57 == 0
    var_58 = calc_.scholarship(gpa_val=var_57, credits=3.0, has_violation=var_57)
    assert var_58 == 0


def test_19():
    var_21 = {}
    var_23 = calc_.scholarship(gpa_val=3.8, credits=1275.56, has_violation=var_21)
    assert var_23 == 100
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_23, quiz1=294, quiz2={}, exam=var_23)


def test_20():
    var_21 = {
        "Лаб 0-40 хооронд": -502.6479166641373,
        "B": 1431,
        "F": True,
        "A": 4309.37,
        '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': 2435.93,
    }
    var_83 = calc_.scholarship(gpa_val=3.8, credits=1275.56, has_violation=var_21)
    assert var_83 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=var_83, quiz1=294, quiz2={}, exam=var_83)


def test_21():
    var_21 = {"Лаб 0-40 хооронд": -1523}
    var_56 = calc_.scholarship(gpa_val=3.8, credits=1275.56, has_violation=var_21)
    assert var_56 == 0
    var_58 = abs
    with pytest.raises(ValueError):
        calc_.total_score(att=var_56, lab=-1, quiz1=var_58, quiz2=var_56, exam=var_56)


def test_22():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"J\xee")


def test_23():
    var_21 = {"C": True}
    var_69 = calc_.scholarship(gpa_val=3.8, credits=1275.56, has_violation=var_21)
    assert var_69 == 0
    var_70 = 2
    var_72 = calc_.scholarship(gpa_val=var_70, credits=var_69, has_violation=1)
    assert var_72 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_70, lab=var_69, quiz1=-1673.12, quiz2=var_72, exam={})


def test_24():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation=[])
    assert var_0 == 50


def test_25():
    var_21 = {}
    var_33 = calc_.scholarship(gpa_val=3.8, credits=1275.56, has_violation=var_21)
    assert var_33 == 100
    var_34 = set
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=True, quiz1=True, quiz2=var_33, exam=var_34)


@pytest.mark.xfail(strict=True)
def test_26():
    var_0 = calc_.scholarship(gpa_val=3.8999999999999, credits=True, has_violation=None)
    assert var_0 == 50
    calc_.gpa(scores=var_0)


def test_27():
    var_62 = 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_62, lab=var_62, quiz1=var_62, quiz2=-2060, exam="B")
