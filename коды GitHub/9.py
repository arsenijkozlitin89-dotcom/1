class SnowFlake:
    def __init__(self, side):
        if side % 2 == 0:
            raise ValueError("Сторона должна быть нечетной")
        self.side = side
        self.grid = self._generate_base(side)

    def _generate_base(self, n):
        grid = [['-' for _ in range(n)] for _ in range(n)]
        mid = n // 2
        for i in range(n):
            grid[mid][i] = '*' 
            grid[i][mid] = '*' 
        return grid

    def thaw(self, steps):
        new_side = max(1, self.side - 2 * steps)
        new_grid = [['-' for _ in range(new_side)] for _ in range(new_side)]
        mid = new_side // 2
        for i in range(new_side):
            new_grid[mid][i] = '*'
            new_grid[i][mid] = '*'
        self.side = new_side
        self.grid = new_grid

    def freeze(self, n):
        new_side = self.side + 2 * n
        new_grid = [['-' for _ in range(new_side)] for _ in range(new_side)]
        mid = new_side // 2
        for i in range(new_side):
            new_grid[mid][i] = '*'
            new_grid[i][mid] = '*'
        self.side = new_side
        self.grid = new_grid

    def thicken(self):
        new_side = self.side + 2
        new_grid = [['-' for _ in range(new_side)] for _ in range(new_side)]
        mid = new_side // 2
        for i in range(new_side):
            for offset in [-1, 0, 1]:
                if 0 <= mid + offset < new_side:
                    new_grid[mid + offset][i] = '*'
                if 0 <= mid + offset < new_side:
                    new_grid[i][mid + offset] = '*'
        self.side = new_side
        self.grid = new_grid

    def show(self):
        for row in self.grid:
            print(" ".join(row))

if __name__ == "__main__":
    print("--- Исходная (5) ---")
    sf = SnowFlake(5)
    sf.show()

    print("\n--- Тает (1 шаг) ---")
    sf.thaw(1)
    sf.show()

    print("\n--- Намораживается (n=2, сторона станет 3 + 4 = 7) ---")
    sf.freeze(2)
    sf.show()

    print("\n--- Утолщается ---")
    sf.thicken()
    sf.show()