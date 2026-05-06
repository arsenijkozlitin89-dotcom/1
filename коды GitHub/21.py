import math

class Car:
    def __init__(self, x, y, angle):
        self.x = x
        self.y = y
        self.angle = angle

    def move(self, distance):
        rad = math.radians(self.angle)
        self.x += distance * math.cos(rad)
        self.y += distance * math.sin(rad)

    def turn(self, new_angle):
        self.angle = new_angle

    def __str__(self):
        return f"Позиция: ({self.x:.2f}, {self.y:.2f}), Направление: {self.angle}°"

class Bus(Car):
    def __init__(self, x, y, angle):
        super().__init__(x, y, angle)
        self.passengers = 0
        self.money = 0.0

    def enter(self, count):
        self.passengers += count

    def exit(self, count):
        self.passengers = max(0, self.passengers - count)

    def move(self, distance):
        self.money += self.passengers * distance * 10
        super().move(distance)

    def __str__(self):
        base_info = super().__str__()
        return f"{base_info} | Пассажиров: {self.passengers}, Деньги: {self.money:.2f}"

# Тест
bus = Bus(0, 0, 0)
bus.enter(10)
bus.move(5)
bus.turn(90)
bus.move(2) 
bus.exit(5)
bus.move(10)

print(bus)