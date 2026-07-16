import json
import time


class Timer:

    def __init__(self):
        self.start_time = 0

    def start(self):
        self.start_time = time.perf_counter()

    def stop(self):
        return round(time.perf_counter() - self.start_time, 4)


def save_maze(filename, maze):

    with open(filename, "w") as file:
        json.dump(maze, file)


def load_maze(filename):

    with open(filename, "r") as file:
        return json.load(file)