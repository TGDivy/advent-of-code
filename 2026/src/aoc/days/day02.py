PATTERN = "roygbv"


def part1(program: str):
    program = program.strip()
    dist = 0
    index = 0
    for c in program:
        dist += 1
        index = (index + 1) % len(PATTERN)
        while c != PATTERN[index]:
            index = (index + 1) % len(PATTERN)
            dist += 1

    return dist


def part2(program: str):
    program = program.strip()

    colors = {}
    for c in program:
        if c in colors:
            colors[c] += 1
        else:
            colors[c] = 1

    dist = 0
    if "r" in colors:
        dist += colors["r"] * 6
        colors.pop("r")
    sub = 0
    for p in PATTERN[::-1]:
        sub += 1
        if not colors:
            continue
        if p in colors:
            dist += colors[p] * 6 - sub
            colors.pop(p)
            sub = 0

    return dist
