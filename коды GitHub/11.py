class Themes:
    def __init__(self, themes_list):
        self.themes = list(themes_list)

    def add_theme(self, value):
        self.themes.append(value)

    def shift_one(self):
        if self.themes:
            self.themes = [self.themes[-1]] + self.themes[:-1]

    def reverse_order(self):
        self.themes.reverse()

    def get_themes(self):
        return tuple(self.themes)

    def get_first(self):
        return self.themes[0] if self.themes else None

tl1 = Themes(['weather', 'rain'])
tl1.add_theme('warm')
print(tl1.get_themes())
tl1.shift_one()
print(tl1.get_first())

tl2 = Themes(['sun', 'feeding'])
tl2.add_theme('cool')
tl2.shift_one()
print(tl2.get_first())
tl2.reverse_order()
print(tl2.get_themes())