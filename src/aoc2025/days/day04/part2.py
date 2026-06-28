import sys


def iterate(grid: list[list[str]]) -> int:
    width = len(grid[0])
    height = len(grid)

    directions = []
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            if dx != 0 or dy != 0:
                directions.append((dx, dy))

    to_remove = []
    for y in range(height):
        for x in range(width):
            if grid[y][x] != "@":
                continue

            rolls = 0
            for dx, dy in directions:
                x2, y2 = x + dx, y + dy
                if 0 <= x2 < width and 0 <= y2 < height and grid[y2][x2] == "@":
                    rolls += 1

            if rolls < 4:
                to_remove.append((x, y))

    for x, y in to_remove:
        grid[y][x] = ""

    return len(to_remove)


def main() -> None:
    data = sys.stdin.read().strip()

    grid = [list(line) for line in data.splitlines()]

    out = 0
    while True:
        num_removed = iterate(grid)
        if num_removed == 0:
            break

        out += num_removed

    print(out)


if __name__ == "__main__":
    main()
