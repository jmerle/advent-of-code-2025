import sys

import networkx as nx


def solve(g: nx.DiGraph, node: str) -> int:
    if node == "out":
        return 1

    return sum(solve(g, neighbor) for neighbor in g.neighbors(node))


def main() -> None:
    data = sys.stdin.read().strip()

    g: nx.DiGraph[str] = nx.DiGraph()
    for line in data.splitlines():
        src, trgs = line.split(": ")

        for trg in trgs.split():
            g.add_edge(src, trg)

    print(solve(g, "you"))


if __name__ == "__main__":
    main()
