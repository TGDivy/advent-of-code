TREE = "#"
GROUND = "."


def part1(input: str):
    grid = input.strip().splitlines()

    count = 0

    for y, row in enumerate(grid):
        for x, val in enumerate(row):
            if val != TREE:
                continue
            cy = y + 1
            cx = x + 1
            while cy < len(grid) and cx < len(row):
                if grid[cy][cx] == TREE and grid[y][cx] == TREE and grid[cy][x] == TREE:
                    count += 1
                cy += 1
                cx += 1

    return count
