DIRECTIONS = {
    "NW": [-1, -1],
    "N":  [ 0, -1],
    "NE": [ 1, -1],
    "SW": [-1,  1],
    "S":  [ 0,  1],
    "SE": [ 1,  1],
    "W":  [-1,  0],
    "E":  [ 1,  0]
}

Grid = dict[tuple[int, int], str]

def create_grid(rows: list[str]) -> Grid:
    grid = {}
    for y, row in enumerate(rows):
        for x, val in enumerate(row):
            grid[(x, y)] = val
    return grid

def create_grid_from_coords(coords: list[tuple[int, int]], value: str = "#") -> Grid:
    grid = {}
    for x, y in coords:
        grid[(int(x), int(y))] = value
    return grid

def print_grid(grid: Grid) -> None:
    if not grid:
        return

    max_x = max(x for x, y in grid.keys())
    max_y = max(y for x, y in grid.keys())

    for y in range(0, max_y + 1):
        row = ""
        for x in range(0, max_x + 1):
            val = grid.get((x, y), ".")
            row += val[0] if val else "."
        print(row)
