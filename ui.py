import tkinter as tk
from tkinter import ttk, messagebox
import time
import random

from config import *
from algorithms import PathfindingAlgorithms

class PathfindingGUI:

    def __init__(self):
        self.root = tk.Tk()

        self.root.title(WINDOW_TITLE)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.configure(bg=BACKGROUND_COLOR)
        self.root.resizable(False, False)

        self.create_widgets()

        self.start = None
        self.goal = None

        self.grid = [[0 for _ in range(28)] for _ in range(28)]

    def create_widgets(self):

        # Title
        title = tk.Label(
            self.root,
            text="SMART PATHFINDING VISUALIZER",
            font=("Segoe UI", 22, "bold"),
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR
        )
        title.pack(pady=15)

        # Main Frame
        self.main_frame = tk.Frame(
            self.root,
            bg=BACKGROUND_COLOR
        )
        self.main_frame.pack(fill="both", expand=True)

        # Left Panel
        self.left_panel = tk.Frame(
            self.main_frame,
            width=220,
            bg=PANEL_COLOR
        )

        self.left_panel.pack(
            side="left",
            fill="y",
            padx=10,
            pady=10
        )

        self.left_panel.pack_propagate(False)

        heading = tk.Label(
            self.left_panel,
            text="Controls",
            font=("Segoe UI", 16, "bold"),
            bg=PANEL_COLOR,
            fg=TEXT_COLOR
        )
        heading.pack(pady=20)

        self.algorithm = ttk.Combobox(
            self.left_panel,
            values=["A*", "BFS", "DFS", "Dijkstra"],
            state="readonly",
            width=18
        )
        self.algorithm.current(0)
        self.algorithm.pack(pady=10)

        tk.Button(
            self.left_panel,
            text="🚀 Find Path",
            width=18,
            height=2,
            bg="#4CAF50",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            command=self.find_path
        ).pack(pady=10)

        tk.Button(
            self.left_panel,
            text="🌀 Generate Maze",
            width=18,
            height=2,
            bg="#2196F3",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            command=self.generate_maze
        ).pack(pady=10)

        tk.Button(
            self.left_panel,
            text="🔄 Reset",
            width=18,
            height=2,
            bg="#f44336",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            command=self.reset_grid
        ).pack(pady=10)

        # Center Panel
        self.center_panel = tk.Frame(
            self.main_frame,
            bg=BACKGROUND_COLOR
        )

        self.center_panel.pack(
            side="left",
            padx=10,
            pady=10
        )

        self.canvas = tk.Canvas(
            self.center_panel,
            width=700,
            height=700,
            bg="white",
            highlightthickness=0
        )

        self.canvas.pack()

        self.draw_grid()

                # ==========================
        # Right Panel
        # ==========================

        self.right_panel = tk.Frame(
            self.main_frame,
            width=220,
            bg=PANEL_COLOR
        )

        self.right_panel.pack(
            side="right",
            fill="y",
            padx=10,
            pady=10
        )

        self.right_panel.pack_propagate(False)

        stats = tk.Label(
            self.right_panel,
            text="Statistics",
            font=("Segoe UI", 16, "bold"),
            bg=PANEL_COLOR,
            fg=TEXT_COLOR
        )

        stats.pack(pady=20)

        self.time_label = tk.Label(
            self.right_panel,
            text="Time: 0 ms",
            bg=PANEL_COLOR,
            fg=TEXT_COLOR,
            font=("Segoe UI", 12)
        )
        self.time_label.pack(pady=10)

        self.path_label = tk.Label(
            self.right_panel,
            text="Path Length: 0",
            bg=PANEL_COLOR,
            fg=TEXT_COLOR,
            font=("Segoe UI", 12)
        )
        self.path_label.pack(pady=10)

        self.nodes_label = tk.Label(
            self.right_panel,
            text="Nodes Visited: 0",
            bg=PANEL_COLOR,
            fg=TEXT_COLOR,
            font=("Segoe UI", 12)
        )
        self.nodes_label.pack(pady=10)

        self.algorithm_label = tk.Label(
            self.right_panel,
            text="Algorithm: A*",
            bg=PANEL_COLOR,
            fg=TEXT_COLOR,
            font=("Segoe UI", 12)
        )
        self.algorithm_label.pack(pady=10)

                # ==========================
        # Legend
        # ==========================

        legend_title = tk.Label(
            self.right_panel,
            text="Legend",
            font=("Segoe UI", 14, "bold"),
            bg=PANEL_COLOR,
            fg=TEXT_COLOR
        )

        legend_title.pack(pady=20)


        legend_items = [
            ("Start Point", "green"),
            ("Goal Point", "red"),
            ("Wall", "black"),
            ("Visited", "skyblue"),
            ("Path", "yellow")
        ]


        for name, color in legend_items:

            frame = tk.Frame(
                self.right_panel,
                bg=PANEL_COLOR
            )

            frame.pack(pady=5)


            box = tk.Label(
                frame,
                width=3,
                height=1,
                bg=color
            )

            box.pack(
                side="left",
                padx=10
            )


            text = tk.Label(
                frame,
                text=name,
                bg=PANEL_COLOR,
                fg=TEXT_COLOR,
                font=("Segoe UI", 10)
            )

            text.pack(
                side="left"
            )

        # Mouse click event
        self.canvas.bind("<Button-1>", self.draw_wall)
        self.canvas.bind("<Shift-Button-1>", self.set_start)
        self.canvas.bind("<Control-Button-1>", self.set_goal)


    def draw_grid(self):

        cell = 25

        for i in range(28):
            for j in range(28):

                x1 = j * cell
                y1 = i * cell

                x2 = x1 + cell
                y2 = y1 + cell

                self.canvas.create_rectangle(
                    x1,
                    y1,
                    x2,
                    y2,
                    outline="lightgray",
                    fill="white"
                )

    def draw_wall(self, event):

        cell = 25

        col = event.x // cell
        row = event.y // cell

        self.grid[row][col] = 1

        x1 = col * cell
        y1 = row * cell

        x2 = x1 + cell
        y2 = y1 + cell

        self.canvas.create_rectangle(
            x1,
            y1,
            x2,
            y2,
            fill="black",
            outline="gray"
        )

    def set_start(self, event):

        cell = 25

        col = event.x // cell
        row = event.y // cell

        self.grid[row][col] = 2

        self.start = (row, col)

        x1 = col * cell
        y1 = row * cell
        x2 = x1 + cell
        y2 = y1 + cell

        self.canvas.create_rectangle(
            x1,
            y1,
            x2,
            y2,
            fill="green",
            outline="gray"
        )

    def set_goal(self, event):

        cell = 25

        col = event.x // cell
        row = event.y // cell

        self.grid[row][col] = 3

        self.goal = (row, col)

        x1 = col * cell
        y1 = row * cell
        x2 = x1 + cell
        y2 = y1 + cell

        self.canvas.create_rectangle(
            x1,
            y1,
            x2,
            y2,
            fill="red",
            outline="gray"
        )

    def animate_visited(self, visited):

        cell = 25

        for row, col in visited:

            if (row, col) == self.start or (row, col) == self.goal:
                continue

            x1 = col * cell
            y1 = row * cell

            x2 = x1 + cell
            y2 = y1 + cell

            self.canvas.create_rectangle(
                x1,
                y1,
                x2,
                y2,
                fill="skyblue",
                outline="gray"
            )

            self.root.update()
            time.sleep(0.02)
    def animate_path(self, path):

        cell = 25

        for row, col in path:

            if (row, col) == self.start or (row, col) == self.goal:
                continue

            x1 = col * cell
            y1 = row * cell

            x2 = x1 + cell
            y2 = y1 + cell

            self.canvas.create_rectangle(
                x1,
                y1,
                x2,
                y2,
                fill="yellow",
                outline="gray"
            )

            self.root.update()
            time.sleep(0.03)

    def generate_maze(self):

        self.canvas.delete("all")
        self.draw_grid()

        cell = 25

        self.grid = [[0 for _ in range(28)] for _ in range(28)]

        self.start = None
        self.goal = None

        for row in range(28):
            for col in range(28):

                if random.random() < 0.30:

                    self.grid[row][col] = 1

                    x1 = col * cell
                    y1 = row * cell
                    x2 = x1 + cell
                    y2 = y1 + cell

                    self.canvas.create_rectangle(
                        x1,
                        y1,
                        x2,
                        y2,
                        fill="black",
                        outline="gray"
                    )   
    def reset_grid(self):

        self.canvas.delete("all")

        self.draw_grid()

        self.grid = [[0 for _ in range(28)] for _ in range(28)]

        self.start = None
        self.goal = None

        self.time_label.config(text="Time: 0 ms")
        self.path_label.config(text="Path Length: 0")
        self.nodes_label.config(text="Nodes Visited: 0")
        self.algorithm_label.config(text="Algorithm: " + self.algorithm.get())

    def find_path(self):
        print("Button Clicked")

        if self.start is None:
            messagebox.showwarning(
                "Warning",
                "Please Select Start Point"
            )
            return

        if self.goal is None:
            messagebox.showwarning(
                "Warning",
                "Please Select Goal Point"
            )
            return

        start_time = time.time()

        algorithm = self.algorithm.get()

        if algorithm == "A*":
            path, visited = PathfindingAlgorithms.astar(
                self.grid,
                self.start,
                self.goal
            ) 

        elif algorithm == "BFS":
            path, visited = PathfindingAlgorithms.bfs(
                self.grid,
                self.start,
                self.goal
            )

        elif algorithm == "DFS":
            path, visited = PathfindingAlgorithms.dfs(
                self.grid,
                self.start,
                self.goal
            )

        elif algorithm == "Dijkstra":
            path, visited = PathfindingAlgorithms.dijkstra(
                self.grid,
                self.start,
                self.goal
            )

        end_time = time.time()

        if not path:
            messagebox.showinfo(
               "Result",
               "No Path Found!"
            )

        self.animate_visited(visited)
    

        self.animate_path(path)

        self.time_label.config(
            text=f"Time: {(end_time-start_time)*1000:.2f} ms"
        )

        self.path_label.config(
            text=f"Path Length: {len(path)}"
        )

        self.nodes_label.config(
            text=f"Nodes Visited: {len(visited)}"
        )

        self.algorithm_label.config(
            text=f"Algorithm: {self.algorithm.get()}"
        )

    def run(self):
        self.root.mainloop()