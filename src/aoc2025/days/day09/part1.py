import sys


def main() -> None:
    data = sys.stdin.read().strip()

    coords = [tuple(map(int, line.split(","))) for line in data.splitlines()]

    out = 0
    for i, (x1, y1) in enumerate(coords):
        for x2, y2 in coords[i + 1 :]:
            out = max(out, (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1))

    print(out)


if __name__ == "__main__":
    main()
