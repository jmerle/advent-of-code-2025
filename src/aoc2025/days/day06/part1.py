import sys


def main() -> None:
    data = sys.stdin.read().strip()

    grid = [line.split() for line in data.splitlines()]
    width = len(grid[0])
    height = len(grid)

    out = 0
    for x in range(width):
        nums = [grid[y][x] for y in range(height - 1)]
        op = grid[-1][x]
        out += eval(op.join(nums))

    print(out)


if __name__ == "__main__":
    main()
