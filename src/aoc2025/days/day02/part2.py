import sys


def is_invalid(value: int) -> bool:
    v = str(value)

    for i in range(1, len(v)):
        if len(v) % i != 0:
            continue

        prefix = v[:i]
        if v == (prefix * (len(v) // i)):
            return True

    return False


def main() -> None:
    data = sys.stdin.read().strip()

    out = 0
    for rng in data.split(","):
        low, high = map(int, rng.split("-"))
        for i in range(low, high + 1):
            if is_invalid(i):
                out += i

    print(out)


if __name__ == "__main__":
    main()
