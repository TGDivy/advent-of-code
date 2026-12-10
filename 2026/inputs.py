import urllib.request


def build_advent_of_code_input_url(day: int):
    return f"https://adventofcode.com/2026/day/{day}/input"


_COOKIE = "_ga=GA1.2.134637479.1796937142; _gid=GA1.2.898790436.1796937142; session=53616c7465645f5f641faba5d26fd663324dd6e4302d077fa0575b22f67ac84dee11786c89f959b9183352507ccf0a711d5a99517c77c7670820e2fe1ce53ed9; _ga_MHSNPJKWC7=GS2.2.s1796937142$o1$g1$t1796937652$j60$l0$h0"


def getInputWithCookie(day: int, cookie: str = _COOKIE):
    url = build_advent_of_code_input_url(day)

    headers = {"cookie": cookie}
    request = urllib.request.Request(url, data=None, headers=headers)
    with urllib.request.urlopen(request) as response:
        lines = []
        for line in response:
            lines.append(line.decode())

        return "".join(lines)


# def postAnswer(day: int, answer: str, cookie: str = _COOKIE):
#     url = f"https://adventofcode.com/2026/day/{day}/answer"
#
#     data: dict[str, urllib.request._DataType] = {"level": day, "answer": answer}
#
#     headers = {"cookie": cookie}
#     request = urllib.request.Request(url, data=data, headers=headers)
#
#     response = urllib.request.urlopen(request)
#
#     return response


if __name__ == "__main__":
    inputs = getInputWithCookie(1)

    print(inputs)
