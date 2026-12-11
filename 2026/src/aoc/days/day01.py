def top3_most_common_ids(input: list[int]) -> list[int]:

    top3 = [0, 0, 0]
    top3_num = [0, 0, 0]

    occurences = {}

    for n in input:
        if n in occurences:
            occurences[n] += 1
        else:
            occurences[n] = 1

        if n in top3_num:
            for i, cv in enumerate(top3_num):
                if cv == n:
                    top3[i] = occurences[n]
                    break
            continue
        for i, cv in enumerate(top3):
            if occurences[n] > cv:
                top3[i] = occurences[n]
                top3_num[i] = n
                break

    return top3_num


def part1(input: str):
    most_common = top3_most_common_ids([int(i) for i in input.splitlines()])

    val = 1
    for n in most_common:
        val *= n

    return val


def top3_least_common_ids(input: list[int]) -> list[int]:

    top3 = [len(input), len(input), len(input)]
    top3_num = [0, 0, 0]

    occurences = {}

    for n in input:
        if n in occurences:
            occurences[n] += 1
        else:
            occurences[n] = 1

    for n, value in occurences.items():
        for i, cv in enumerate(top3):
            if max(top3) == cv and occurences[n] < cv:
                top3[i] = occurences[n]
                top3_num[i] = n
                break

    return top3_num


def part2(input: str):
    most_common = top3_least_common_ids([int(i) for i in input.splitlines()])

    val = 1
    for n in most_common:
        val *= n

    return val

    return "solution2"
