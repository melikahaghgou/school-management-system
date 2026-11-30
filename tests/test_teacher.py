from models import Teacher, Course


def test_init():
    t1 = Teacher(1, "mina", "karimi")

    assert t1.id == 1 and t1.name == "mina" and t1.family == "karimi" and t1.courses == []


def test_str():
    t1 = Teacher(1, "mina", "karimi")

    assert str(t1) == "1\tmina\tkarimi"


def test_eq():
    t1 = Teacher(1, "mina", "karimi")
    t2 = Teacher(1, "sara", "ahmadi")
    t3 = Teacher(2, "mina", "karimi")

    assert t1 == t2 and t1 != t3 and t1 == 1


def test_edit_info():
    t1 = Teacher(1, "mina", "karimi")
    t1.edit_info("sara", "ahmadi")

    assert t1.name == "sara" and t1.family == "ahmadi" and t1.id == 1


def test_courses_are_not_shared():
    t1 = Teacher(1, "mina", "karimi")
    t2 = Teacher(2, "sara", "ahmadi")

    t1.courses.append(Course(10, "java", 3))

    assert len(t1.courses) == 1 and t2.courses == []


def test_course_in_teacher_courses():
    t1 = Teacher(1, "mina", "karimi")
    t1.courses.append(Course(10, "java", 3))

    assert Course(10, "java", 3) in t1.courses and Course(20, "c#", 2) not in t1.courses


def test_info(capsys):
    t1 = Teacher(1, "mina", "karimi")
    t1.courses.append(Course(10, "java", 3))

    t1.info()
    out = capsys.readouterr().out

    assert "id: 1" in out and "name: mina" in out and "family: karimi" in out and "10\tjava" in out