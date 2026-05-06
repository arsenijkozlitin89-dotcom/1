class ДобрыйИфрит:
    def __init__(self, высота, имя, доброта):
        self.высота = высота
        self.имя = имя
        self.доброта = доброта

    def изменить_доброту(self, значение):
        self.доброта = max(0, self.доброта + значение)

    def __add__(self, число):
        return ДобрыйИфрит(self.высота + число, self.имя, self.доброта)

    def __call__(self, аргумент):
        return аргумент * self.доброта // self.высота

    def __str__(self):
        return f"Good Ifrit {self.имя}, height {self.высота}, goodness {self.доброта}"

    def __eq__(self, other):
        if not isinstance(other, ДобрыйИфрит): return False
        return (self.доброта == other.доброта and 
                self.высота == other.высота and 
                self.имя == other.имя)

    def __lt__(self, other):
        if not isinstance(other, ДобрыйИфрит): return NotImplemented
        if self.доброта != other.доброта:
            return self.доброта < other.доброта
        if self.высота != other.высота:
            return self.высота < other.высота
        return self.имя < other.имя

    def __le__(self, other): return self.__lt__(other) or self.__eq__(other)
    def __gt__(self, other): return not self.__le__(other)
    def __ge__(self, other): return not self.__lt__(other)
    def __ne__(self, other): return not self.__eq__(other)

print("--- Тест 1 ---")
gi = ДобрыйИфрит(80, "Hazrul", 3)
gi.изменить_доброту(4)
print(gi)
gi1 = gi + 15
print(gi1)
print(gi(31))

print("\n--- Тест 2 ---")
gi = ДобрыйИфрит(80, "Hazrul", 3)
gi1 = ДобрыйИфрит(80, "Dalziel", 1)
print(gi < gi1)
gi1.изменить_доброту(2)
print(gi > gi1)
print(gi, gi1, sep='\n')