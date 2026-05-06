from datetime import date

class Person:
    def __init__(self, last_name, birth_date):
        self.last_name = last_name
        self.birth_date = birth_date

    def get_age(self):
        today = date.today()
        age = today.year - self.birth_date.year - ((today.month, today.day) < (self.birth_date.month, self.birth_date.day))
        return age

    def info(self):
        return f"Фамилия: {self.last_name}, Возраст: {self.get_age()}, Дата рождения: {self.birth_date}"

class Applicant(Person):
    def __init__(self, last_name, birth_date, faculty):
        super().__init__(last_name, birth_date)
        self.faculty = faculty

    def info(self):
        return f"[Абитуриент] {super().info()}, Факультет: {self.faculty}"

class Student(Applicant):
    def __init__(self, last_name, birth_date, faculty, course):
        super().__init__(last_name, birth_date, faculty)
        self.course = course

    def info(self):
        return f"[Студент] {super().info()}, Курс: {self.course}"

class Teacher(Person):
    def __init__(self, last_name, birth_date, faculty, position, experience):
        super().__init__(last_name, birth_date)
        self.faculty = faculty
        self.position = position
        self.experience = experience

    def info(self):
        return f"[Преподаватель] {super().info()}, Факультет: {self.faculty}, Должность: {self.position}, Стаж: {self.experience} лет"

if __name__ == "__main__":
    database = [
        Applicant("Курбанов", date(2008, 12, 13), "IT"),
        Student("Алтунина", date(2008, 8, 3), "Экономика", 2),
        Teacher("Сидоров", date(2003, 1, 17), "Информатика", "Профессор", 1),
        Applicant("Баканова", date(2009, 12, 10), "Лингвистика"),
        Student("Козлитин", date(2008, 8, 16), "IT", 1)
    ]

    print("--- Полная информация из базы ---")
    for person in database:
        print(person.info())

    print("\n--- Поиск по возрасту ---")
    min_age = int(input("Введите минимальный возраст: "))
    max_age = int(input("Введите максимальный возраст: "))

    found = [p for p in database if min_age <= p.get_age() <= max_age]

    if found:
        for p in found:
            print(p.info())
    else:
        print("Никого не найдено.")