class TArray:
    def __init__(self, size=0, initial_value=None):
        if isinstance(size, TArray):
            self.size = size.size
            self.data = list(size.data)
        else:
            self.size = size
            if initial_value is not None:
                self.data = [initial_value] * self.size
            else:
                self.data = [0.0] * self.size

    def input_data(self):
        """Ввод данных с клавиатуры"""
        print(f"Введите {self.size} элементов через пробел:")
        self.data = list(map(float, input().split()))
        self.size = len(self.data)

    def output_data(self):
        """Вывод данных"""
        print(self.data)

    def find_max(self):
        """Поиск максимума"""
        return max(self.data) if self.data else None

    def find_min(self):
        """Поиск минимума"""
        return min(self.data) if self.data else None

    def sort_array(self):
        """Сортировка"""
        self.data.sort()

    def get_sum(self):
        """Сумма элементов"""
        return sum(self.data)

    def __add__(self, value):
        """Перегрузка оператора + (добавление элемента)"""
        new_arr = TArray(self)
        new_arr.data.append(float(value))
        new_arr.size = len(new_arr.data)
        return new_arr

    def __mul__(self, scalar):
        """Перегрузка оператора * (умножение на число)"""
        new_arr = TArray(self.size)
        new_arr.data = [x * scalar for x in self.data]
        return new_arr

if __name__ == "__main__":
    arr = TArray(5, 10.0)
    print("Initial array:")
    arr.output_data()

    arr.input_data()
    print("Inputted array:")
    arr.output_data()

    print(f"Max: {arr.find_max()}")
    print(f"Min: {arr.find_min()}")
    print(f"Sum: {arr.get_sum()}")

    arr.sort_array()
    print("Sorted array:")
    arr.output_data()

    arr_copy = TArray(arr)
    print("Copied array:")
    arr_copy.output_data()

    arr_plus = arr + 99.0
    print("After adding 99.0:")
    arr_plus.output_data()

    arr_mult = arr * 2
    print("After multiplication by 2:")
    arr_mult.output_data()