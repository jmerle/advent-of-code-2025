import sys

from ortools.linear_solver import pywraplp  # type: ignore[import-untyped]


def main() -> None:
    data = sys.stdin.read().strip()

    out = 0
    for line in data.splitlines():
        buttons = []
        joltages = []

        for token in line.split():
            if token[0] == "(":
                buttons.append(list(map(int, token[1:-1].split(","))))
            elif token[0] == "{":
                joltages = list(map(int, token[1:-1].split(",")))

        solver = pywraplp.Solver.CreateSolver("SAT")

        presses = [solver.IntVar(0, solver.infinity(), f"button-{i}") for i in range(len(buttons))]

        for i, joltage in enumerate(joltages):
            vars = [presses[j] for j, button in enumerate(buttons) if i in button]
            solver.Add(sum(vars) == joltage)

        solver.Minimize(sum(presses))
        solver.Solve()
        out += int(solver.Objective().Value())

    print(out)


if __name__ == "__main__":
    main()
