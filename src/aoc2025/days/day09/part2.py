import sys

from shapely import Polygon, box


def get_area(poly: Polygon, x1: int, y1: int, x2: int, y2: int) -> int:
    if not poly.contains(box(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))):
        return 0

    return (abs(x2 - x1) + 1) * (abs(y2 - y1) + 1)


def main() -> None:
    data = sys.stdin.read().strip()

    coords = [tuple(map(int, line.split(","))) for line in data.splitlines()]
    poly = Polygon(coords + [coords[0]])

    out = 0
    for i, (x1, y1) in enumerate(coords):
        for x2, y2 in coords[i + 1 :]:
            out = max(out, get_area(poly, x1, y1, x2, y2))

    print(out)


if __name__ == "__main__":
    main()
