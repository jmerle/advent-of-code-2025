import sys


def main() -> None:
    data = sys.stdin.read().strip()

    ranges_section, ingredients_section = data.split("\n\n")

    ranges = []
    for line in ranges_section.splitlines():
        low, high = map(int, line.split("-"))
        ranges.append((low, high))

    out = 0
    for line in ingredients_section.splitlines():
        ingredient = int(line)

        if any(low <= ingredient <= high for low, high in ranges):
            out += 1

    print(out)


if __name__ == "__main__":
    main()
