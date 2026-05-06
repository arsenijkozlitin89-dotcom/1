class ВоздушныйЗамок:
    def __init__(self, высота, колво_облаков, цвет):
        self.высота = высота
        self.колво_облаков = колво_облаков
        self.цвет = цвет

    def изменить_высоту(self, значение):
        self.высота = max(0, self.высота + значение)

    def __add__(self, n):
        self.колво_облаков += n
        self.высота += n // 5
        return self

    def __call__(self, прозрачность):
        return (self.высота // прозрачность) * self.колво_облаков

    def __str__(self):
        return f"Воздушный замок на высоте {self.высота} м, цвет: {self.цвет}, облаков: {self.колво_облаков}"

    def __eq__(self, other):
        if not isinstance(other, ВоздушныйЗамок): return False
        return (self.колво_облаков == other.колво_облаков and 
                self.высота == other.высота and 
                self.цвет == other.цвет)

    def __lt__(self, other):
        if not isinstance(other, ВоздушныйЗамок): return NotImplemented
        if self.колво_облаков != other.колво_облаков:
            return self.колво_облаков < other.колво_облаков
        if self.высота != other.высота:
            return self.высота < other.высота
        return self.цвет < other.цвет

    def __le__(self, other): return self.__lt__(other) or self.__eq__(other)
    def __gt__(self, other): return not self.__le__(other)
    def __ge__(self, other): return not self.__lt__(other)
    def __ne__(self, other): return not self.__eq__(other)

замок1 = ВоздушныйЗамок(100, 10, "белый")
замок2 = ВоздушныйЗамок(150, 10, "синий")

print(замок1) 

замок1.изменить_высоту(-150) 
print(f"Высота после изменения: {замок1.высота}")

замок1 + 20  
print(f"После добавления облаков: {замок1}")

видимость = замок1(5) 
print(f"Видимость: {видимость}")

print(f"Замок1 меньше Замок2? {замок1 < замок2}")