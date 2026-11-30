from models import Teacher, Course


def test_init():
    t1 = Teacher(1, "mina", "karimi")

    assert t1.id == 1
    assert t1.name == "mina"
    assert t1.family == "karimi"
    assert t1.courses == []


def test_str():
    t1 = Teacher(1, "mina", "karimi")

    assert str(t1) == "1\tmina\tkarimi"


def test_eq():
    t1 = Teacher(1, "mina", "karimi")
    t2 = Teacher(1, "sara", "ahmadi")
    t3 = Teacher(2, "mina", "karimi")

    assert t1 == t2
    assert t1 != t3
    assert t1 == 1


def test_edit_info():
    t1 = Teacher(1, "mina", "karimi")
    t1.edit_info("sara", "ahmadi")

    assert t1.name == "sara"
    assert t1.family == "ahmadi"
    assert t1.id == 1


def test_courses_are_not_shared():
    t1 = Teacher(1, "mina", "karimi")
    t2 = Teacher(2, "sara", "ahmadi")

    t1.courses.append(Course(10, "java", 3))

    assert len(t1.courses) == 1
    assert t2.courses == []


def test_course_in_teacher_courses():
    t1 = Teacher(1, "mina", "karimi")
    t1.courses.append(Course(10, "java", 3))

    assert Course(10, "java", 3) in t1.courses
    assert Course(20, "c#", 2) not in t1.courses


def test_info(capsys):
    t1 = Teacher(1, "mina", "karimi")
    t1.courses.append(Course(10, "java", 3))

    t1.info()
    out = capsys.readouterr().out

    assert "id: 1" in out
    assert "name: mina" in out
    assert "family: karimi" in out
    assert "10\tjava" in out