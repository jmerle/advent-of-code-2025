import sys
from itertools import permutations


def check_presses(target: str, buttons: list[list[int]], order: tuple[int, ...]) -> bool:
    state = ["."] * len(target)

    for button in order:
        for idx in buttons[button]:
            state[idx] = "#."[int(state[idx] == "#")]

        if "".join(state) == target:
            return True

    return False


def main() -> None:
    data = sys.stdin.read().strip()

    out = 0
    for line in data.splitlines():
        target = ""
        buttons = []

        for token in line.split():
            if token[0] == "[":
                target = token[1:-1]
            elif token[0] == "(":
                buttons.append(list(map(int, token[1:-1].split(","))))

        for presses in range(1, len(buttons) + 1):
            if any(check_presses(target, buttons, order) for order in permutations(range(len(buttons)), presses)):
                out += presses
                break

    print(out)


if __name__ == "__main__":
    main()
