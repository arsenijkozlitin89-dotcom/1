class Talking:
    def __init__(self, name):
        self.name = name
        self._yes_count = 0
        self._no_count = 0
        self._turn = 0 
    def to_answer(self):
        if self._turn % 2 == 0:
            self._yes_count += 1
            self._turn += 1
            return "moore-moore"
        else:
            self._no_count += 1
            self._turn += 1
            return "meow-meow"

    def number_yes(self):
        return self._yes_count

    def number_no(self):
        return self._no_count

tk = Talking('Pussy')
print(tk.to_answer())
print(tk.to_answer())
print(tk.to_answer())
print(f'{tk.name} says "yes" {tk.number_yes()} times, "no" {tk.number_no()} times')

print("-" * 10)
tk = Talking('Pussy')
tk1 = Talking('Barsik')
print(tk.to_answer())
print(tk1.to_answer())
print(tk1.to_answer())
print(tk1.to_answer())
print(f'{tk.name} says "yes" {tk.number_yes()} times, "no" {tk.number_no()} times')
print(f'{tk1.name} says "yes" {tk1.number_yes()} times, "no" {tk1.number_no()} times')