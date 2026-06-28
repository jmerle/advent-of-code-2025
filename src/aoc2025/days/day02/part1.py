import sys


def is_invalid(value: int) -> bool:
    v = str(value)
    mid = len(v) // 2
    return v[:mid] == v[mid:]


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
