import random


class Maze:

    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols

        self.grid = [
            [0 for _ in range(cols)]
            for _ in range(rows)
        ]

    def clear(self):

        self.grid = [
            [0 for _ in range(self.cols)]
            for _ in range(self.rows)
        ]

    def random_maze(self, density=0.30):

        self.clear()

        for i in range(self.rows):
            for j in range(self.cols):

                if random.random() < density:
                    self.grid[i][j] = 1

        self.grid[0][0] = 0
        self.grid[self.rows-1][self.cols-1] = 0

    def toggle_wall(self, row, col):

        if self.grid[row][col] == 0:
            self.grid[row][col] = 1
        else:
            self.grid[row][col] = 0

    def get_grid(self):
        return self.grid