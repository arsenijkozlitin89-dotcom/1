class Robot:
    def __init__(self, x: int, y: int):
        self.x = max(0, min(100, x))
        self.y = max(0, min(100, y))
        self.history = [(self.x, self.y)]
        self.last_path = [(self.x, self.y)]

    def move(self, commands: str) -> list[tuple[int, int]]:
        self.last_path = [(self.x, self.y)]
        directions = {'N': (0, 1), 'S': (0, -1), 'E': (1, 0), 'W': (-1, 0)}
        
        for cmd in commands:
            dx, dy = directions.get(cmd, (0, 0))
            new_x, new_y = self.x + dx, self.y + dy
            
            if 0 <= new_x <= 100 and 0 <= new_y <= 100:
                self.x, self.y = new_x, new_y
                self.last_path.append((self.x, self.y))
        
        return [(self.x, self.y)]

    def path(self) -> list[tuple[int, int]]:
        return self.last_path

robot = Robot(50, 50)
print(robot.path()) 
print(robot.move("NNE")) 
print(robot.path()) 