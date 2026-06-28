import sys


def check_fit(shapes: list[list[str]], width: int, height: int, quantities: list[int]) -> bool:
    available_cells = width * height

    required_cells = 0
    for shape, amount in zip(shapes, quantities):
        required_cells += amount * "".join(shape).count("#")

    return required_cells <= available_cells


def main() -> None:
    data = sys.stdin.read().strip()

    sections = data.split("\n\n")
    shapes = [section.splitlines()[1:] for section in sections[:-1]]

    out = 0
    for line in sections[-1].splitlines():
        parts = line.split(": ")
        width, height = map(int, parts[0].split("x"))
        quantities = list(map(int, parts[1].split()))

        if check_fit(shapes, width, height, quantities):
            out += 1

    print(out)


if __name__ == "__main__":
    main()
