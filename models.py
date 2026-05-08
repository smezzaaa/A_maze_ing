import random

class Cell():
    def __init__(self, x: int, y: int, walls: list, available: bool):
        self.x = x
        self.y = y
        self.walls = walls
        self.available = available

    def ft_visited(self) -> bool:
        for x in self.walls:
            if x != 1:
                return(True)
        return(False)

class Grid():
    def __init__(self, height: int, width: int):
        self.height = height
        self.width = width

    def generate_grid(self) -> list[list]: #forse si potrebbero usare i generatori
        grid: list[list] = []
        for y in range(0, self.height):
            for x in range(0, self.width):
                new_cell = Cell(x, y, [1, 1, 1, 1], True)
                grid.append(new_cell)
        return(grid)
    
    def get_cell(self, grid: list[list], x: int, y: int) -> Cell:
        for cell in grid:
            if (cell.x == x) & (cell.y == y):
                return cell
        raise ValueError(f"Cell not found at x={x}, y={y}")
    
    def forty_two_pattern(self, grid: list[list]):
        half_w: int = round(self.width / 3)
        half_h: int = round(self.height / 3)
        pattern: list = [
            "4   222",
            "4     2",
            "444 222",
            "  4 2",
            "  4 222",
        ]
        if (half_h * half_w < 35):
            raise Exception("Grid too small!")
        curr_y: int = half_h
        for s in pattern:
            curr_x: int = half_w
            if ((curr_x >= half_w) & (curr_x < (half_w * 2))) & ((curr_y >= half_h) & (curr_y < (half_h * 2))):
                for c in s:
                    if (c == "4") | (c == "2"):
                        cell = self.get_cell(grid, curr_x, curr_y)
                        cell.available = False
                    curr_x += 1
                curr_y += 1

    def get_start(self) -> Cell:
            x: int = random.randint(0, self.width)
            y: int = random.randint(0, self.height)
            cell: Cell = self.getcell(x, y)
            if cell.available == True:
                return (cell)

    def find_neighbour(self, curr_cell: Cell, news: list) -> Cell:
        wall: str = random.choice(news)
        if wall == "N":
            neighbour: Cell = self.get_cell(curr_cell.x, (curr_cell.y - 1))
            if neighbour.ft_visited() == False:
                curr_cell.walls[0] = 0
                neighbour.walls[2] = 0
            else:
                return(curr_cell)
        elif wall == "E":
            curr_cell.walls[1] = 0
            neighbour: Cell = self.get_cell((curr_cell.x + 1), curr_cell.y)
            neighbour.walls[3] = 0
        elif wall == "S":
            curr_cell.walls[2] = 0
            neighbour: Cell = self.get_cell(curr_cell.x, (curr_cell.y + 1))
            neighbour.walls[0] = 0
        elif wall == "W":
            curr_cell.walls[3] = 0
            neighbour: Cell = self.get_cell((curr_cell.x - 1), curr_cell.y)
            neighbour.walls[1] = 0
        return(neighbour)

    def ft_carving(self, grid: list[list]):
        start: Cell = g.get_start()
        news: list = ["N", "E", "S", "W"]
        curr_cell: Cell = start
        while not n.ft_visited():
            n: Cell = self.find_neighbour(curr_cell, news)
            if n != curr_cell:
                curr_cell = n


    
def ascii_visualizer(new_grid: list[list], height: int, width: int):
    n_s: str = "---+" #trattino in + perche viene + precisa
    for b in range(width - 1):
        n_s += "--+"
    print(n_s)
    for cell in new_grid:
        curr_x: int = cell.x
        curr_y: int = cell.y
        if curr_x == 0:
            w_e: str = "|"
        if curr_x < (width):
                if (cell.ft_visited() == False) & (cell.available == True):
                    w_e += "  |"
                elif (cell.available != True):
                    w_e += "xx|"
                #elif (cell.ft_visited() == True):
        if curr_x == (width - 1):
            print(w_e)
            print(n_s)

if __name__ == "__main__":
    #funzione di parsing per file config
    height = 15
    width = 21
    g = Grid(height, width)
    new_grid = g.generate_grid()
    g.forty_two_pattern(new_grid)
    ascii_visualizer(new_grid, height, width)