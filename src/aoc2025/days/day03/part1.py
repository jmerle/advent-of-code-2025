import sys


def main() -> None:
    data = sys.stdin.read().strip()

    out = 0
    for line in data.splitlines():
        bank = list(map(int, line))

        max_joltage = 0
        for i, a in enumerate(bank):
            for b in bank[i + 1 :]:
                max_joltage = max(max_joltage, a * 10 + b)

        out += max_joltage

    print(out)


if __name__ == "__main__":
    main()
