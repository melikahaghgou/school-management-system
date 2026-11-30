
from models import School, Student, Teacher, Course, Classroom


def test_init():
    school = School("sama")

    assert school.name == "sama" and school.students == [] and school.teachers == [] and school.courses == [] and school.classrooms == []


def test_find_methods():
    school = School("sama")
    student = Student(1, "ali", "rezaei")
    teacher = Teacher(2, "mina", "karimi")
    course = Course(3, "python", 3)
    classroom = Classroom(4, "A")

    school.students.append(student)
    school.teachers.append(teacher)
    school.courses.append(course)
    school.classrooms.append(classroom)

    assert school.find_student(1) == student and school.find_teacher(2) == teacher and school.find_course(3) == course and school.find_classroom(4) == classroom


def test_find_methods_not_found():
    school = School("sama")

    assert school.find_student(1) is None and school.find_teacher(1) is None and school.find_course(1) is None and school.find_classroom(1) is None


def test_add_methods():
    school = School("sama")
    student = Student(1, "ali", "rezaei")
    teacher = Teacher(2, "mina", "karimi")
    course = Course(3, "python", 3)

    assert school.add_student(student) and school.add_teacher(teacher) and school.add_course(course)


def test_add_duplicate_items():
    school = School("sama")
    student = Student(1, "ali", "rezaei")
    teacher = Teacher(2, "mina", "karimi")
    course = Course(3, "python", 3)

    school.add_student(student)
    school.add_teacher(teacher)
    school.add_course(course)

    assert not school.add_student(Student(1, "sara", "ahmadi")) and not school.add_teacher(Teacher(2, "sara", "ahmadi")) and not school.add_course(Course(3, "java", 4))


def test_remove_student():
    school = School("sama")
    student = Student(1, "ali", "rezaei")
    school.students.append(student)

    school.remove_student(1)

    assert school.find_student(1) is None


def test_remove_teacher():
    school = School("sama")
    teacher = Teacher(1, "mina", "karimi")
    school.teachers.append(teacher)

    school.remove_teacher(1)

    assert school.find_teacher(1) is None


def test_remove_course():
    school = School("sama")
    course = Course(1, "python", 3)
    school.courses.append(course)

    school.remove_course(1)

    assert school.find_course(1) is None


def test_remove_classroom():
    school = School("sama")
    classroom = Classroom(1, "A")
    school.classrooms.append(classroom)

    school.remove_classroom(1)

    assert school.find_classroom(1) is None


def test_cannot_remove_student_in_classroom():
    school = School("sama")
    student = Student(1, "ali", "rezaei")
    classroom = Classroom(1, "A")

    school.students.append(student)
    classroom.students.append(student)
    school.classrooms.append(classroom)

    school.remove_student(1)

    assert school.find_student(1) == student


def test_cannot_remove_teacher_in_classroom():
    school = School("sama")
    teacher = Teacher(1, "mina", "karimi")
    classroom = Classroom(1, "A")

    school.teachers.append(teacher)
    classroom.teacher = teacher
    school.classrooms.append(classroom)

    school.remove_teacher(1)

    assert school.find_teacher(1) == teacher


def test_cannot_remove_course_in_classroom():
    school = School("sama")
    course = Course(1, "python", 3)
    classroom = Classroom(1, "A")

    school.courses.append(course)
    classroom.course = course
    school.classrooms.append(classroom)

    school.remove_course(1)

    assert school.find_course(1) == course
