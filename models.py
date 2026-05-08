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
                    #print(curr_x, curr_y, cell.available) 
                    curr_x += 1
                curr_y += 1
        #for i in range(len(grid)):
        #    print(grid[i].available)

def ascii_visualizer(height: int, width: int):
    g = Grid(height, width)
    new_grid = g.generate_grid()
    g.forty_two_pattern(new_grid)
    n_s: str = "---+" #trattino in + perche viene + precisa
    for b in range(g.width - 1):
        n_s += "--+"
    print(n_s)
    for i in range(len(new_grid)):
        curr_x: int = new_grid[i].x
        curr_y: int = new_grid[i].y
        if curr_x == 0:
            w_e: str = "|  "
        elif curr_x < (width):
                if (new_grid[i].ft_visited() == False) & (new_grid[i].available == True):
                    w_e += "|  "
                elif (new_grid[i].available != True):
                    w_e += "|xx"
        if curr_x == 19:
            w_e += "|"
            print(w_e)
            print(n_s)

if __name__ == "__main__":
    #funzione di parsing per file config
    ascii_visualizer(15, 20) #aggiungere condizioni di visualizzazione del logo 42 (es. if cell.x == True print(1))