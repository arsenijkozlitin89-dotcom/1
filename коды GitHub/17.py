class Worker:
    def __init__(self, name, position, experience):
        self.name = name
        self.position = position
        self.experience = experience

    def _get_years_suffix(self, n):
        if 11 <= n % 100 <= 14:
            return "лет"
        last_digit = n % 10
        if last_digit == 1:
            return "год"
        if 2 <= last_digit <= 4:
            return "года"
        return "лет"

    def print_info(self):
        suffix = self._get_years_suffix(self.experience)
        print(f"Имя: {self.name} Должность: {self.position} Стаж: {self.experience} {suffix}")

worker1 = Worker("Марат", "Программист", 3)
worker1.print_info()
print()

worker2 = Worker("Соня", "Маркетолог", 9)
worker2.print_info()
print()

worker3 = Worker("Маша", "Аналитик", 6)
worker3.print_info()
print()