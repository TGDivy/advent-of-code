import urllib.request


def get_aoc_challenge_input(day: int, cookie: str):
    url = f"https://adventofcode.com/2026/day/{day}/input"

    headers = {"cookie": cookie}
    request = urllib.request.Request(url, data=None, headers=headers)

    with urllib.request.urlopen(request) as response:
        lines = []
        for line in response:
            lines.append(line.decode())

        return "".join(lines)
