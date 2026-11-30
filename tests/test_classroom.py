
from models import Classroom, Student, Teacher, Course


def test_init():
    c1 = Classroom(1, "A")

    assert c1.id == 1 and c1.name == "A" and c1.students == [] and c1.teacher is None and c1.course is None


def test_str():
    c1 = Classroom(1, "A")

    assert str(c1) == "1\tA"


def test_eq():
    c1 = Classroom(1, "A")
    c2 = Classroom(1, "B")
    c3 = Classroom(2, "A")

    assert c1 == c2 and c1 != c3 and c1 == 1


def test_change_classroom_course():
    classroom = Classroom(1, "A")
    course = Course(10, "python", 3)
    teacher = Teacher(1, "mina", "karimi")
    student = Student(1, "ali", "rezaei")

    teacher.courses.append(course)
    student.courses.append(course)
    classroom.teacher = teacher
    classroom.students.append(student)

    new_course = Course(20, "java", 4)
    classroom.change_classroom_course(new_course)

    assert classroom.course == new_course and classroom.teacher is None and classroom.students == []


def test_change_classroom_teacher():
    classroom = Classroom(1, "A")
    course = Course(10, "python", 3)
    teacher = Teacher(1, "mina", "karimi")

    classroom.course = course
    teacher.courses.append(course)
    classroom.change_classroom_teacher(teacher)

    assert classroom.teacher == teacher


def test_add_student_to_classroom():
    classroom = Classroom(1, "A")
    student = Student(1, "ali", "rezaei")

    classroom.add_student_to_classroom(student)

    assert student in classroom.students and len(classroom.students) == 1


def test_remove_student_from_classroom():
    classroom = Classroom(1, "A")
    student = Student(1, "ali", "rezaei")
    classroom.students.append(student)

    classroom.remove_student_from_classroom(student)

    assert student not in classroom.students and len(classroom.students) == 0
