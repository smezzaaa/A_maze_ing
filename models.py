class Cell():
    def __init__(self, x: int, y: int, walls: dict[str, bool]):
        self.x = x
        self.y = y
        self.walls = walls

    def ft_visited(self) -> bool:
        for x in self.walls.values():
            if x != True:
                return(True)
        return(False)

class Grid():
    def __init__(self, height: int, width: int):
        self.height = height
        self.width = width

    def generate_grid(self) -> list[list]: #forse si potrebbero usare i generatori
        grid: list[list] = []
        for x in range(0, self.width):
            l: list[tuple] = []
            for y in range(0, self.height):
                #new_cell = Cell(x, y, {"N":True, "W":True, "S":True, "E":True})
                coord: tuple[int, int] = ()
                coord += (x,)
                coord += (y,)
                l.append(coord)
            grid.append(l)
        return(grid)

def ascii_visualizer(height: int, width: int):
    g = Grid(height, width)
    new_grid = g.generate_grid()
    n_s: str = "---+" #trattino in + perche viene + precisa
    for b in range(g.width - 1):
        n_s += "--+"
    print(n_s)
    for x in new_grid:
        w_e: str = "|  "
        for y in range(g.width):
            cell = Cell(x, y, {"N":True, "W":True, "S":True, "E":True})
            if cell.ft_visited() == False:
                w_e += "|  "
        print(w_e)
        print(n_s)

if __name__ == "__main__":
    #funzione di parsing per file config
    ascii_visualizer(20, 15) #aggiungere condizioni di visualizzazione del logo 42 (es. if cell.x == True print(1))