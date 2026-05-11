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
       # raise ValueError(f"Cell not found at x={x}, y={y}")
    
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

    def get_start(self, grid: list[list]) -> Cell:
            x: int = random.randint(0, (self.width - 1))
            y: int = random.randint(0, (self.height - 1))
            cell: Cell = self.get_cell(grid, x, y)
            if (cell.available == True):
                return (cell)
    
    def maze_generator(self, grid):
        #grid: list[list] = self.generate_grid()
        self.forty_two_pattern(grid)
        self.ft_carving(grid)
        
    def check_neighbours(self, grid: list[list], curr_cell: Cell) -> list:
        n_list: list = []
        if (curr_cell.y - 1) >= 0:
            neighbour: Cell = self.get_cell(grid, curr_cell.x, (curr_cell.y - 1))
            if (neighbour.ft_visited() == False) & (neighbour.available == True):
                n_list.append("N")
        if self.width >= (curr_cell.x + 1):
            neighbour = self.get_cell(grid, (curr_cell.x + 1), curr_cell.y)
            if (neighbour.ft_visited() == False) & (neighbour.available == True):
                n_list.append("E")
        if self.height >= (curr_cell.y + 1):
            neighbour = self.get_cell(grid, curr_cell.x, (curr_cell.y + 1))
            if (neighbour.ft_visited() == False) & (neighbour.available == True):
                n_list.append("S")
        if (curr_cell.x - 1) >= 0:
            neighbour = self.get_cell(grid, (curr_cell.x - 1), curr_cell.y)
            if (neighbour.ft_visited() == False) & (neighbour.available == True):
                n_list.append("W")
        print(f"lista: {n_list}")
        if len(n_list) == 0:
            return([0])
        return(n_list)

    def find_neighbour(self, curr_cell: Cell, news: list, grid: list[list]) -> Cell: #capire come sistemare i get senza doverle far diventare metodi di grid
        wall: str = random.choice(news)
        if wall == "N":
            neighbour: Cell = self.get_cell(grid, curr_cell.x, (curr_cell.y - 1))
            curr_cell.walls[0] = 0
            neighbour.walls[2] = 0
        elif wall == "E":
            curr_cell.walls[1] = 0
            neighbour: Cell = self.get_cell(grid, (curr_cell.x + 1), curr_cell.y)
            neighbour.walls[3] = 0
        elif wall == "S":
            curr_cell.walls[2] = 0
            neighbour: Cell = self.get_cell(grid, curr_cell.x, (curr_cell.y + 1))
            neighbour.walls[0] = 0
        elif wall == "W":
            curr_cell.walls[3] = 0
            neighbour: Cell = self.get_cell(grid, (curr_cell.x - 1), curr_cell.y)
            neighbour.walls[1] = 0
        return(neighbour)

    def ft_carving(self, grid: list[list]):
        start: Cell = self.get_start(grid)
        path: list = []
        curr_cell: Cell = start
        err_list = [0]
        #self.check_neighbours(grid, curr_cell)
        while (self.check_neighbours(grid, curr_cell) != [0]):
            news: list = self.check_neighbours(grid, curr_cell)
            if news != [0]:
                n: Cell = self.find_neighbour(curr_cell, news, grid)
                path.append(curr_cell)
                curr_cell = n
            else:
                for x in range(len(path), 0):
                    curr_cell = path[x]
                    if check_neighbours(grid, curr_cell) != [0]:
                        x = 0
            print(curr_cell.walls)
        
        
        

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
                elif (cell.ft_visited() == True):
                    w_e += ":)|"
        if curr_x == (width - 1):
            print(w_e)
            print(n_s)

if __name__ == "__main__":
    #funzione di parsing per file config
    height = 15
    width = 21
    g: Grid = Grid(height, width)
    new_grid = g.generate_grid()
    g.forty_two_pattern(new_grid)
    print("== entire grid ==")
    for x in new_grid:
        print(x.walls)
    print("=== Mazeeeeeeeeeeeeeeeeeeeeeeeee ===")
    g.maze_generator(new_grid)

    #for x in new_grid:
    #    print(x.walls)
    ascii_visualizer(new_grid, height, width)