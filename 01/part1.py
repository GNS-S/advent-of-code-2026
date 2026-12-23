from collections import defaultdict
from math import prod
from os import path

INPUT_DIR = path.dirname(path.realpath(__file__))
INPUT_PATH = f"{INPUT_DIR}/input.txt"


def main():
    nums = parse_input()
    counts = defaultdict(int)

    for n in nums:
        counts[n] += 1

    most_common_three = sorted(counts.items(), key=lambda x: x[1])[-3:]
    print(prod([int(x[0]) for x in most_common_three]))


def parse_input() -> list[str]:
    with open(INPUT_PATH, "r") as f:
        lines = f.read().strip().split("\n")
        return lines


if __name__ == "__main__":
    main()
