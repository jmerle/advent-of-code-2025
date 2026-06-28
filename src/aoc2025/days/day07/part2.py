import sys
from functools import cache

grid: list[str]


@cache
def count_routes(x: int, y: int) -> int:
    global grid

    out = 1
    while y + 1 < len(grid):
        y += 1

        if grid[y][x] != "^":
            continue

        for x2 in [x - 1, x + 1]:
            out += count_routes(x2, y)

        break

    return out


def main() -> None:
    data = sys.stdin.read().strip()

    global grid
    grid = data.splitlines()
    x, y = len(grid[0]) // 2, 0

    print((count_routes(x, y) + 1) // 2)


if __name__ == "__main__":
    main()
