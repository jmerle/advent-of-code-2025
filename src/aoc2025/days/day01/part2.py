import sys


def main() -> None:
    data = sys.stdin.read().strip()

    dial = 50
    out = 0

    for line in data.splitlines():
        direction = -1 if line[0] == "L" else 1
        amount = int(line[1:])

        for _ in range(amount):
            dial = (dial + direction) % 100
            if dial == 0:
                out += 1

    print(out)


if __name__ == "__main__":
    main()
