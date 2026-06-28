import sys


def remove_least_significant_digit(bank: str) -> str:
    best_value = 0

    for i in range(len(bank)):
        best_value = max(best_value, int(bank[:i] + bank[i + 1 :]))

    return str(best_value)


def main() -> None:
    data = sys.stdin.read().strip()

    out = 0
    for line in data.splitlines():
        bank = line
        while len(bank) > 12:
            bank = remove_least_significant_digit(bank)

        out += int(bank)

    print(out)


if __name__ == "__main__":
    main()
