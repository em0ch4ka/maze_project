import tkinter as tk
import random
from collections import deque

CELL = 24
COLS = 25
ROWS = 17
WIDTH = CELL * COLS
HEIGHT = CELL * ROWS

DIRS = [(0, -1), (1, 0), (0, 1), (-1, 0)]
OPPOSITE = [2, 3, 0, 1]

class Cell:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.walls = [True, True, True, True]
        self.visited = False

def cell_index(x, y):
    return y * COLS + x

def cell_at(grid, x, y):
    if 0 <= x < COLS and 0 <= y < ROWS:
        return grid[cell_index(x, y)]
    return None

def generate_maze(grid):
    for c in grid:
        c.visited = False
        c.walls = [True, True, True, True]
    current = grid[0]
    current.visited = True
    stack = []
    while True:
        neighbors = []
        for i, (dx, dy) in enumerate(DIRS):
            n = cell_at(grid, current.x + dx, current.y + dy)
            if n and not n.visited:
                neighbors.append((n, i))
        if neighbors:
            n, i = random.choice(neighbors)
            current.walls[i] = False
            n.walls[OPPOSITE[i]] = False
            stack.append(current)
            current = n
            current.visited = True
        elif stack:
            current = stack.pop()
        else:
            break

def bfs_path(grid, start, goal):
    q = deque()
    q.append((start.x, start.y))
    prev = {(start.x, start.y): None} 
    while q:
        x, y = q.popleft()
        if (x, y) == (goal.x, goal.y):
            path = []
            cur = (x, y)
            while cur:
                path.append(cur)
                cur = prev[cur]
            path.reverse()
            return path
        c = cell_at(grid, x, y)
        for i, (dx, dy) in enumerate(DIRS):
            if not c.walls[i]:
                nx, ny = x + dx, y + dy
                if (nx, ny) not in prev:
                    prev[(nx, ny)] = (x, y)
                    q.append((nx, ny))
    return None

class App:
    def __init__(self, root):
        self.root = root
        root.title("Лабиринт (Tkinter)")
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
        self.canvas.pack()
        self.grid = [Cell(x, y) for y in range(ROWS) for x in range(COLS)]
        generate_maze(self.grid)
        self.start = cell_at(self.grid, 0, 0)
        self.end = cell_at(self.grid, COLS - 1, ROWS - 1)
        self.draw()
        btn_frame = tk.Frame(root)
        btn_frame.pack()

        
        tk.Button(btn_frame, text="Жаңа лабиринт", command=self.new_maze).pack(side=tk.LEFT)
        tk.Button(btn_frame, text="Жолды табу", command=self.find_path).pack(side=tk.LEFT)

        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Button-3>", self.on_right_click)

    def draw(self, path=None):
        self.canvas.delete("all")
        for c in self.grid:
            x = c.x * CELL
            y = c.y * CELL
            self.canvas.create_rectangle(x, y, x + CELL, y + CELL, fill="white", outline="")
            if c.walls[0]:
                self.canvas.create_line(x, y, x + CELL, y)
            if c.walls[1]:
                self.canvas.create_line(x + CELL, y, x + CELL, y + CELL)
            if c.walls[2]:
                self.canvas.create_line(x + CELL, y + CELL, x, y + CELL)
            if c.walls[3]:
                self.canvas.create_line(x, y + CELL, x, y)
        if path:
            for (px, py) in path:
                self.canvas.create_rectangle(
                    px * CELL + 4, py * CELL + 4,
                    px * CELL + CELL - 4, py * CELL + CELL - 4,
                    fill="#6fa6ff", outline=""
                )
        self.canvas.create_rectangle(
            self.start.x * CELL + 4, self.start.y * CELL + 4,
            self.start.x * CELL + CELL - 4, self.start.y * CELL + CELL - 4,
            fill="green"
        )
        self.canvas.create_rectangle(
            self.end.x * CELL + 4, self.end.y * CELL + 4,
            self.end.x * CELL + CELL - 4, self.end.y * CELL + CELL - 4,
            fill="red"
        )

    def new_maze(self):
        generate_maze(self.grid)
        self.draw()

    def find_path(self):
        p = bfs_path(self.grid, self.start, self.end)
        self.draw(path=p)

    def on_click(self, event):
        gx = event.x // CELL
        gy = event.y // CELL
        if 0 <= gx < COLS and 0 <= gy < ROWS:
            self.start = cell_at(self.grid, gx, gy)
            self.draw()

    def on_right_click(self, event):
        gx = event.x // CELL
        gy = event.y // CELL
        if 0 <= gx < COLS and 0 <= gy < ROWS:
            self.end = cell_at(self.grid, gx, gy)
            self.draw()

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
