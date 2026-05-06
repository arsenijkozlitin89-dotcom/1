class Client:
    def __init__(self, code, name, date, money, proc):
        self.__code = code
        self.__name = name
        self.__date = date
        self.__money = money
        self.__proc = proc

    def get_code(self): return self.__code
    def get_money(self): return self.__money
    def get_proc(self): return self.__proc

    def __str__(self):
        return f"ID: {self.__code} | ФИО: {self.__name} | Дата: {self.__date} | Вклад: {self.__money} | %: {self.__proc}"

class Bank:
    def __init__(self):
        self.clientBase = []

    def addClient(self, client):
        self.clientBase.append(client)

    def showByMoney(self, money):
        print(f"--- Клиенты с вкладом > {money} ---")
        for c in self.clientBase:
            if c.get_money() > money:
                print(c)

    def showByCode(self, code):
        print(f"--- Поиск по коду {code} ---")
        for c in self.clientBase:
            if c.get_code() == code:
                print(c)
                return
        print("Клиент не найден")

    def showByProc(self, proc):
        print(f"--- Клиенты с % > {proc} ---")
        for c in self.clientBase:
            if c.get_proc() > proc:
                print(c)

bank = Bank()
bank.addClient(Client(1, "Алтинина М.Д.", "01.01.2020", 50000, 5.5))
bank.addClient(Client(2, "Пожидаева С.А.", "15.05.2021", 150000, 8.0))
bank.addClient(Client(3, "Курбанов М.А.", "10.10.2022", 200000, 5.0))
bank.addClient(Client(4, "Козлитин А.А.", "13.3.2024", 300000, 1.0))

bank.showByMoney(40000)
bank.showByCode(2)
bank.showByProc(5.0)