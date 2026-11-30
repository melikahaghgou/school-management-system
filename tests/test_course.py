
from models import Course


def test_init():
    c1 = Course(1, "python", 3)

    assert c1.id == 1 and c1.name == "python" and c1.units == 3 and c1.scores == 0.0


def test_str():
    c1 = Course(1, "python", 3)

    assert str(c1) == "1\tpython\t3"


def test_eq():
    c1 = Course(1, "python", 3)
    c2 = Course(1, "java", 4)
    c3 = Course(2, "python", 3)

    assert c1 == c2 and c1 != c3 and c1 == 1


def test_edit_info():
    c1 = Course(1, "python", 3)
    c1.edit_info("java", 4)

    assert c1.name == "java" and c1.units == 4 and c1.id == 1
