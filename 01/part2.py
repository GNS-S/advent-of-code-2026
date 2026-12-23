from collections import defaultdict
from math import prod

from part1 import parse_input


def main():
    nums = parse_input()
    counts = defaultdict(int)

    for n in nums:
        counts[n] += 1

    least_common_three = sorted(counts.items(), key=lambda x: x[1])[:3]
    print(prod([int(x[0]) for x in least_common_three]))


if __name__ == "__main__":
    main()
