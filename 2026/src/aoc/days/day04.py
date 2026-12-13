def number_of_insutrctions_in_barcode(barcode: str) -> int:
    if not barcode:
        return 0

    # def get_instruction(ins):
    #     print(ins)
    #     if len(ins) > len(barcode):
    #         return []
    #     for i, c in enumerate(barcode):
    #         if c != ins[i % len(ins)] and c != "?":
    #             break
    #     else:
    #         return ins
    #
    #     if ins[i % len(ins)] == "?":
    #         ins[i % len(ins)] = c
    #         return get_instruction(ins)
    #
    #     ans = get_instruction((len(ins) + 1) * ["?"])
    #     return ans
    #
    # instruction = get_instruction([barcode[0]])

    instruction = ["?"]
    while True:
        for i, c in enumerate(barcode):
            if c != instruction[i % len(instruction)] and c != "?":
                break
        else:
            break

        if instruction[i % len(instruction)] == "?":
            instruction[i % len(instruction)] = c
            continue

        instruction = (len(instruction) + 1) * ["?"]

    return len(instruction)


def part1(input: str) -> int:
    barcodes = [s.strip() for s in input.splitlines()]

    instructions = 0

    for barcode in barcodes:
        instructions += number_of_insutrctions_in_barcode(barcode)

    return instructions


def part2(input: str) -> int:
    barcode = "".join([s.strip() for s in input.splitlines()])

    return number_of_insutrctions_in_barcode(barcode)
