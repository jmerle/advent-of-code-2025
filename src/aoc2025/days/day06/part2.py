import re
import sys


def process_nums(nums: list[str]) -> list[str]:
    out = []

    num_length = max(map(len, nums))
    for i in range(num_length - 1, -1, -1):
        out.append("".join(num[i] for num in nums))

    return [str(int(num)) for num in out]


def main() -> None:
    data = sys.stdin.read()

    grid = data.splitlines()
    width = len(grid[0])
    height = len(grid)

    start = 0
    out = 0

    col_widths = [len(v) for v in re.findall(r"( +)", grid[-1])]
    col_widths[-1] += 1

    for width in col_widths:
        nums = [grid[y][start : start + width] for y in range(height - 1)]
        op = grid[-1][start]

        out += eval(op.join(process_nums(nums)))
        start += width + 1

    print(out)


if __name__ == "__main__":
    main()
