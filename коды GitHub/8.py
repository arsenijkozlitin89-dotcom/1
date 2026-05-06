class Snow:
    def __init__(self, count: int):
        self.count = count

    def __add__(self, n):
        return Snow(self.count + n)

    def __sub__(self, n):
        return Snow(self.count - n)

    def __mul__(self, n):
        return Snow(self.count * n)

    def __truediv__(self, n):
        return Snow(self.count // n)

    def makeSnow(self, row_size: int) -> str:
        if row_size <= 0:
            return ""
        
        rows = []
        remaining = self.count
        
        while remaining > 0:
            current_row_count = min(remaining, row_size)
            rows.append("*" * current_row_count)
            remaining -= current_row_count
            
        return "\n".join(rows)

snow_obj = Snow(10)
print(f"Изначально: {snow_obj.count}")

snow_obj = snow_obj + 5   # 15
snow_obj = snow_obj - 3   # 12
snow_obj = snow_obj * 2   # 24
snow_obj = snow_obj / 4   # 6

print(f"После операций: {snow_obj.count}")
print("Снежинки (по 2 в ряду):")
print(snow_obj.makeSnow(2))