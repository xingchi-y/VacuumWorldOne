import random

class VacuumEnvironment:
    # 3x3 vacuum world environment
    def __init__(self, size=3, num_dirt=3):
        self.size = size
        self.grid = [[0 for _ in range(size)] for _ in range(size)]  # 0=clean, 1=dirty
        self.place_dirt(num_dirt)
        self.agent_pos = (random.randint(0, size - 1), random.randint(0, size - 1))

    def place_dirt(self, num):
        count = 0
        while count < num:
            i, j = random.randint(0, self.size - 1), random.randint(0, self.size - 1)
            if self.grid[i][j] == 0:
                self.grid[i][j] = 1
                count += 1

    def is_clean(self):
        return all(all(cell == 0 for cell in row) for row in self.grid)
