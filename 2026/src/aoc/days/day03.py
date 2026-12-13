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


def part2(input: str):
    grid = input.strip().splitlines()

    def within_bounds(x, y):
        return y >= 0 and y < len(grid) and x >= 0 and x < len(grid[0])

    count = 0

    for y, row in enumerate(grid):
        for x, val in enumerate(row):
            if val != TREE:
                continue
            cy = y
            while cy < len(grid):
                cx = x + 1
                while cx < len(row):
                    if (
                        grid[cy][cx] == TREE
                        and within_bounds(cy + cx - x, cx + y - cy)
                        and grid[cy + cx - x][cx + y - cy] == TREE
                        and within_bounds(y + cx - x, x + y - cy)
                        and grid[y + cx - x][x + y - cy] == TREE
                    ):
                        count += 1
                    cx += 1
                cy += 1

    return count
