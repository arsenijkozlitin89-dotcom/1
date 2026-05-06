class Product:
    def __init__(self, name, shop, price):
        self.__name = name
        self.__shop = shop
        self.__price = price

    @property
    def name(self): return self.__name

    @property
    def shop(self): return self.__shop

    @property
    def price(self): return self.__price

    def __add__(self, other):
        return self.__price + other.price

    def __str__(self):
        return f"Товар: {self.__name} | Магазин: {self.__shop} | Цена: {self.__price} руб."

class Warehouse:
    def __init__(self, products):
        self.__products = products

    def get_by_index(self, index):
        try:
            return self.__products[index]
        except IndexError:
            return "Ошибка: Индекс вне диапазона."

    def get_by_name(self, name):
        for p in self.__products:
            if p.name.lower() == name.lower():
                return p
        return "Товар не найден."

    def sort_by_shop(self):
        self.__products.sort(key=lambda x: x.shop)

    def sort_by_name(self):
        self.__products.sort(key=lambda x: x.name)

    def sort_by_price(self):
        self.__products.sort(key=lambda x: x.price)

    def display_all(self):
        for p in self.__products:
            print(p)

p1 = Product("Хлеб", "Магнит", 50)
p2 = Product("Молоко", "Пятерочка", 80)
p3 = Product("Яблоки", "Магнит", 120)

warehouse = Warehouse([p1, p2, p3])

print("--- По индексу 1 ---")
print(warehouse.get_by_index(1))

print("\n--- По названию 'Хлеб' ---")
print(warehouse.get_by_name("Хлеб"))

print("\n--- Сортировка по магазину ---")
warehouse.sort_by_shop()
warehouse.display_all()

print("\n--- Сортировка по цене ---")
warehouse.sort_by_price()
warehouse.display_all()

print("\n--- Сложение цен (Хлеб + Молоко) ---")
print(f"Сумма: {p1 + p2} руб.")