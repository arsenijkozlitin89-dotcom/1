import string

class Alphabet:
    def __init__(self, lang, letters):
        self.lang = lang
        self.letters = letters

    def print_letters(self):
        print(f"Буквы ({self.lang}): {' '.join(self.letters)}")

    def letters_num(self):
        return len(self.letters)

class EngAlphabet(Alphabet):
    __letters_num = 26

    def __init__(self, lang, letters_str):
        letters_list = list(letters_str)
        super().__init__(lang, letters_list)

    def is_en_letter(self, char):
        return char in self.letters

    def letters_num(self):
        return EngAlphabet.__letters_num

    @staticmethod
    def example():
        return "Hello, this is an English text example."

# --- Тесты ---
if __name__ == "__main__":
    eng_alpha = EngAlphabet('En', string.ascii_uppercase)

    eng_alpha.print_letters()

    print(f"Количество букв: {eng_alpha.letters_num()}")

    print(f"Буква 'F' в алфавите? {eng_alpha.is_en_letter('F')}")

    print(f"Буква 'Щ' в алфавите? {eng_alpha.is_en_letter('Щ')}")

    print(f"Пример текста: {EngAlphabet.example()}")