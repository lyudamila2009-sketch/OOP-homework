from functools import total_ordering


@total_ordering
class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}
        self.mentor_check_list = {}

    # Оценка лектора студентОМ
    def rate_lecture(self, lecturer, course, grade):
        student_fio = self.name + self.surname
        if student_fio in lecturer.students_check_list and course in lecturer.grades:
            return 'Этот студент уже оценил курс'
        else:
            lecturer.students_check_list[student_fio] = 1
            if isinstance(lecturer,
                          Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
                if course in lecturer.grades:
                    lecturer.grades[course] += [grade]
                    # return 'Оценка за эту лекцию уже есть'
                else:
                    lecturer.grades[course] = [grade]
            else:
                return 'Ошибка'

    def average_rate_student(self):
        test_list = list(self.grades.values())
        # return print(f'Результат функции:{self.grades}')
        new_list = []
        for elem in test_list:
            # print(elem)
            new_list.extend(elem)
        if len(new_list) == 0:
            return 0
        else:
            return sum(new_list) / len(new_list)

    def __str__(self):
        return (
            f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {self.average_rate_student()}\n'
            f'Курсы в процессе изучения: {', '.join(f'{course}' for course in self.courses_in_progress)}\n'
            f'Завершенные курсы: {', '.join(f'{course}' for course in self.finished_courses)}\n')

    def __eq__(self, other):
        return self.average_rate_student() == other.average_rate_student()

    def __gt__(self, other):
        return self.average_rate_student() > other.average_rate_student()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        self.students_check_list = {}


print('\n***   Задание 1  ***\n')

from functools import total_ordering


@total_ordering
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_rate(self):
        test_list = list(self.grades.values())
        # return print(f'Результат функции:{self.grades}')
        new_list = []
        for elem in test_list:
            # print(elem)
            new_list.extend(elem)
        return sum(new_list) / len(new_list)

    def __str__(self):
        return (f'Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за лекции: {self.average_rate()} ')

    def __eq__(self, other):
        return self.average_rate() == other.average_rate()

    def __gt__(self, other):
        return self.average_rate() > other.average_rate()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        # self.courses_attached = []

    # Оценка домашнего задания студента лекторОМ
    def rate_hw(self, student, course, grade):
        mentor_fio = self.name + self.surname
        if mentor_fio in student.mentor_check_list and course in student.grades:
            return 'Этот лектор уже оценил студента'
        else:
            student.mentor_check_list[mentor_fio] = 1
            if isinstance(student,
                          Student) and course in self.courses_attached and course in student.courses_in_progress:
                if course in student.grades:
                    student.grades[course] += [grade]
                else:
                    student.grades[course] = [grade]
            else:
                return 'Ошибка'

    def __str__(self):
        return (f'Имя: {self.name}\nФамилия: {self.surname}')


# Функция для подсчета средней оценки за домашние задания по всем студентам в рамках конкретного курса
# (в качестве аргументов принимаем список студентов и название курса);
def calc_average_other_students(course, list_student):
    sum_list = []
    result = 0
    for x in list_student:
        if isinstance(x, Student) and course in x.grades and x.grades != 0:
            sum_list += x.grades[course]
            result = sum(sum_list) / len(sum_list)
        else:
            result = 0
    print(
        f'Средняя оценка студентов {', '.join(f'{name.name} {name.surname}' for name in list_student)} по курсу {course} - {result}')


# Функция для подсчета средней оценки за лекции всех лекторов в рамках курса
# (в качестве аргумента принимаем список лекторов и название курса).
def calc_average_other_lecturers(course, list_lecturer):
    sum_list = []
    result = 0
    for x in list_lecturer:
        if isinstance(x, Lecturer) and course in x.grades and x.grades != 0:
            sum_list += x.grades[course]
            result = sum(sum_list) / len(sum_list)
        else:
            result = 0
    print(
        f'Средняя оценка лекторов {', '.join(f'{name.name} {name.surname}' for name in list_lecturer)} по курсу {course} - {result}')


lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')

print(isinstance(lecturer, Mentor))  # True
print(isinstance(reviewer, Mentor))  # True
print(lecturer.courses_attached)  # []
print(reviewer.courses_attached)  # []

print('\n***   Задание 2   ***\n')

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python']
lecturer.courses_attached += ['Python', 'C++', 'Java']
reviewer.courses_attached += ['Python', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(lecturer.grades)  # {'Python': [7]}

print('\n***   Задание 3 п.1   ***\n')

# Имя: Some
# Фамилия: Buddy
some_reviewer = Reviewer('Some', 'Buddy')
some_reviewer.courses_attached += ['Python', 'Java', 'C++', 'Git']
print(f'{some_reviewer}\n')

# Имя: Some
# Фамилия: Buddy
# Средняя оценка за лекции: 9.9
student_1 = Student('Ruoy', 'Eman', 'M')
student_1.courses_in_progress += ['Python', 'Java', 'C++']

more_student = Student('Anna', 'Smith', 'F')
more_student.courses_in_progress += ['Python']

some_lecturer = Lecturer('Some', 'Buddy')
some_lecturer.courses_attached += ['Python', 'Java', 'C++', 'Git']

student_1.rate_lecture(some_lecturer, 'Python', 10)
more_student.rate_lecture(some_lecturer, 'Python', 9.7)
more_student.rate_lecture(some_lecturer, 'Python', 10)
student_1.rate_lecture(some_lecturer, 'Java', 10)
student_1.rate_lecture(some_lecturer, 'C++', 9.9)
student_1.rate_lecture(some_lecturer, 'Java', 8)

some_reviewer.rate_hw(student_1, 'Java', 8.8)
some_reviewer.rate_hw(student_1, 'C++', 9.9)
some_reviewer.rate_hw(student_1, 'Python', 10)

print(f'{some_lecturer}\n')

# Имя: Ruoy
# Фамилия: Eman
# Средняя оценка за домашние задания: 9.9
# Курсы в процессе изучения: Python, Git
# Завершенные курсы: Введение в программирование
some_student = Student('Ruoy', 'Eman', 'M')
some_student.courses_in_progress += ['Python', 'Git']
some_student.finished_courses += ['Введение в проограммирование']

some_reviewer.rate_hw(some_student, 'Python', 10)
some_reviewer.rate_hw(some_student, 'Java', 10)
some_reviewer.rate_hw(some_student, 'Python', 9)
some_reviewer.rate_hw(some_student, 'Git', 9.8)
some_reviewer.rate_hw(some_student, 'Введение в программирование', 10)

print(some_student)

print('***   Задание 3 п.2   ***\n')
print(lecturer == some_lecturer)
print(lecturer <= some_lecturer)
print(lecturer != some_lecturer)

print(student_1 == some_student)
print(student_1 <= some_student)
print(student_1 >= some_student)

print('\n***   Задание 4   ***\n')

Alexander = Student('Alexander', 'Ivanov', 'M')
Alexander.courses_in_progress += ['Python', 'Java']

Petr = Student('Petr', 'Petrov', 'M')
Petr.courses_in_progress += ['Python', 'Java', 'C++']

lecturer_FI = Lecturer('Fedor', 'Ivushkin')
lecturer_FI.courses_attached += ['Python', 'Git']

lecturer_MK = Lecturer('Mikhail', 'Korobov')
lecturer_MK.courses_attached += ['Введение в программирование', 'Java', 'C++']

reviewer_KD = Reviewer('Konstantin', 'Dudkin')
reviewer_KD.courses_attached += ['Python', 'Java']

reviewer_VV = Reviewer('Vladimir', 'Volkov')
reviewer_VV.courses_attached += ['Java', 'C++']

Alexander.rate_lecture(lecturer_FI, 'Python', 10)
Alexander.rate_lecture(lecturer_MK, 'Java', 10)

Petr.rate_lecture(lecturer_MK, 'Java', 9.7)
Petr.rate_lecture(lecturer_MK, 'C++', 8)
Petr.rate_lecture(lecturer_FI, 'Python', 10)

reviewer_KD.rate_hw(Alexander, 'Python', 5)
reviewer_KD.rate_hw(Petr, 'Java', 10)

reviewer_VV.rate_hw(Alexander, 'Java', 2)
reviewer_VV.rate_hw(Petr, 'C++', 10)

print(f'Средняя оценка студентов:\n{Alexander.average_rate_student()}')
print(Petr.average_rate_student())

print(f'Средняя оценка лекторов:\n{lecturer_MK.average_rate()}')
print(lecturer_FI.average_rate())

calc_average_other_students('Java', [Alexander, Petr])
calc_average_other_students('Git', [Alexander, Petr])
calc_average_other_students('C++', [Alexander, Petr])

calc_average_other_lecturers('Python', [lecturer_FI])
calc_average_other_lecturers('Java', [lecturer_MK])
