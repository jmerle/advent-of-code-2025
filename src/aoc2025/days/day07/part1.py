import sys


def count_splits(grid: list[str], x: int, y: int, seen: set[tuple[int, int]]) -> int:
    out = 0
    while y + 1 < len(grid):
        y += 1

        if grid[y][x] != "^":
            continue

        split_happened = False
        for x2 in [x - 1, x + 1]:
            if (x2, y) not in seen:
                seen.add((x2, y))
                out += count_splits(grid, x2, y, seen)
                split_happened = True

        if split_happened:
            out += 1

        break

    return out


def main() -> None:
    data = sys.stdin.read().strip()

    grid = data.splitlines()
    x, y = len(grid[0]) // 2, 0

    print(count_splits(grid, x, y, set()))


if __name__ == "__main__":
    main()
