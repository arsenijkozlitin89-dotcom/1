class Bus:
    def __init__(self, capacity, max_speed):
        self.speed = 0.0
        self.capacity = capacity
        self.max_speed = max_speed
        self.passengers = []
        self.seats = {i: None for i in range(1, capacity + 1)} 

    @property
    def hasEmptySeats(self):
        return None in self.seats.values()

    def change_speed(self, delta):
        """Увеличение/уменьшение скорости"""
        self.speed = max(0.0, min(self.max_speed, self.speed + delta))

    def board(self, names):
        """Посадка пассажиров"""
        if isinstance(names, str):
            names = [names]
        
        new_passengers = []
        for name in names:
            free_seat = next((s for s, p in self.seats.items() if p is None), None)
            if free_seat:
                self.seats[free_seat] = name
                new_passengers.append(name)
            else:
                print(f"Нет мест для {name}")
        
        self.passengers.extend(new_passengers)
        return new_passengers

    def alight(self, names):
        """Высадка пассажиров"""
        if isinstance(names, str):
            names = [names]
            
        for name in names:
            if name in self.passengers:
                for s, p in self.seats.items():
                    if p == name:
                        self.seats[s] = None
                        break
                self.passengers.remove(name)

    def __contains__(self, name):
        """Оператор 'in'"""
        return name in self.passengers

    def __iadd__(self, names):
        """Оператор '+=' (посадка)"""
        self.board(names)
        return self

    def __isub__(self, names):
        """Оператор '-=' (высадка)"""
        self.alight(names)
        return self

    def __str__(self):
        return (f"Bus(Speed: {self.speed}, Passengers: {self.passengers}, "
                f"Free seats: {list(self.seats.values()).count(None)})")

if __name__ == "__main__":
    bus = Bus(capacity=3, max_speed=100)

    bus += "Ivan"
    bus += ["Maria", "Petr"]
    print(f"After boarding: {bus}")
    print(f"Has empty seats: {bus.hasEmptySeats}")

    print(f"Is Maria in bus? {'Maria' in bus}")
    print(f"Is Alex in bus? {'Alex' in bus}")

    bus.change_speed(50)
    print(f"Speed after +50: {bus.speed}")
    bus.change_speed(-120)
    print(f"Speed after -120: {bus.speed}")

    bus -= "Maria"
    bus -= "Ivan"
    print(f"After alighting: {bus}")
    print(f"Has empty seats: {bus.hasEmptySeats}")