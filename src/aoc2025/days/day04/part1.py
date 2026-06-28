import sys


def main() -> None:
    data = sys.stdin.read().strip()

    grid = [list(line) for line in data.splitlines()]
    width = len(grid[0])
    height = len(grid)

    directions = []
    for dx in range(-1, 2):
        for dy in range(-1, 2):
            if dx != 0 or dy != 0:
                directions.append((dx, dy))

    out = 0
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
                out += 1

    print(out)


if __name__ == "__main__":
    main()
