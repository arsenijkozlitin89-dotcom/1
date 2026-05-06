class Wizard:
    def __init__(self, name, rating, age):
        self.name = name
        self.rating = rating
        self.age = age

    def change_rating(self, value):
        new_rating = self.rating + value
        if new_rating > 100: new_rating = 100
        elif new_rating < 1: new_rating = 1
        
        actual_diff = new_rating - self.rating
        self.rating = new_rating
        
        age_change = abs(actual_diff) // 10
        if actual_diff > 0:
            self.age = max(18, self.age - age_change)
        elif actual_diff < 0:
            self.age += age_change

    def __iadd__(self, string):
        if isinstance(string, str):
            self.change_rating(len(string))
            return self
        return NotImplemented

    def __call__(self, num):
        return (num - self.age) * self.rating

    def __str__(self):
        return f"Wizard {self.name} with {self.rating} rating looks {self.age} years old"

    def __eq__(self, other):
        if not isinstance(other, Wizard): return False
        return (self.rating, self.age, self.name) == (other.rating, other.age, other.name)

    def __lt__(self, other):
        if not isinstance(other, Wizard): return NotImplemented
        return (self.rating, self.age, self.name) < (other.rating, other.age, other.name)

    def __le__(self, other): return self.__lt__(other) or self.__eq__(other)
    def __gt__(self, other): return not self.__le__(other)
    def __ge__(self, other): return not self.__lt__(other)
    def __ne__(self, other): return not self.__eq__(other)

if __name__ == "__main__":
    w1 = Wizard("Harry", 50, 25)
    print(f"Старт: {w1}")

    w1.change_rating(20) 
    print(f"После change_rating(20): {w1}")

    w1 += "SuperMagicSpell" 
    print(f"После += 'SuperMagicSpell': {w1}")

    print(f"Результат вызова (100): {w1(100)}")

    w2 = Wizard("Draco", 50, 25)
    print(f"w1 == w2? {w1 == w2}")
    print(f"w1 > w2? {w1 > w2}")