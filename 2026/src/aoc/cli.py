import os
import importlib
import sys
import argparse
from aoc.utils import get_aoc_challenge_input


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="AOC-2026",
        description="Solves puzzles for AOC-2026",
    )
    parser.add_argument(
        "day",
        help="AOC day to be solved (1-25)",
        type=int,
        choices=range(1, 26),
        metavar="DAY",
    )
    parser.add_argument(
        "--part", default=1, help="challenge part", type=int, choices=[1, 2]
    )
    args = parser.parse_args()

    aoc_cookie = os.getenv("AOC_COOKIE")
    if not aoc_cookie:
        sys.exit("AOC_COOKIE isn't set")

    try:
        day_module = importlib.import_module(f"aoc.days.day{args.day:02}")
    except ModuleNotFoundError:
        sys.exit(f"Solution for day: {args.day} has not yet been implemented")

    try:
        solver = getattr(day_module, f"part{args.part}")
    except AttributeError:
        sys.exit(
            f"Solution for day: {args.day}, part: {args.part} has not yet been implemented"
        )

    print(f"Solving AOC {args.day}.{args.part}")

    challenge_input = get_aoc_challenge_input(args.day, aoc_cookie)

    print(f"Solution --> {solver(challenge_input)}")
