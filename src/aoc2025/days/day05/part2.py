import sys


def main() -> None:
    data = sys.stdin.read().strip()

    ranges_section, _ = data.split("\n\n")

    ranges = []
    for line in ranges_section.splitlines():
        low, high = map(int, line.split("-"))
        ranges.append((low, high))

    merged = list[list[int]]()
    for low, high in sorted(ranges):
        if len(merged) == 0 or low > merged[-1][1]:
            merged.append([low, high])
        elif high > merged[-1][1]:
            merged[-1][1] = high

    print(sum(high - low + 1 for low, high in merged))


if __name__ == "__main__":
    main()
