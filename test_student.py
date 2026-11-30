from models import Student, Course


def test_init():
    s1 = Student(1, "ali", "rezaei")

    assert s1.id == 1
    assert s1.name == "ali"
    assert s1.family == "rezaei"
    assert s1.courses == []


def test_str():
    s1 = Student(1, "ali", "rezaei")

    assert str(s1) == "1\tali\trezaei"


def test_eq():
    s1 = Student(1, "ali", "rezaei")
    s2 = Student(1, "sara", "ahmadi")
    s3 = Student(2, "ali", "rezaei")

    assert s1 == s2
    assert s1 != s3
    assert s1 == 1


def test_edit_info():
    s1 = Student(1, "ali", "rezaei")
    s1.edit_info("reza", "ahmadi")

    assert s1.name == "reza"
    assert s1.family == "ahmadi"
    assert s1.id == 1


def test_courses_are_not_shared():
    s1 = Student(1, "ali", "rezaei")
    s2 = Student(2, "sara", "ahmadi")

    s1.courses.append(Course(10, "java", 3))

    assert len(s1.courses) == 1
    assert s2.courses == []


def test_info(capsys):
    s1 = Student(1, "ali", "rezaei")
    course = Course(10, "java", 3)
    course.scores = 15.0
    s1.courses.append(course)

    s1.info()
    out = capsys.readouterr().out

    assert "id: 1" in out
    assert "name: ali" in out
    assert "family: rezaei" in out
    assert "10\tjava\t15.0" in out