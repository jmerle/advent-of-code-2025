import sys
from functools import cache

import networkx as nx


@cache
def solve(g: nx.DiGraph, node: str, dac: bool, fft: bool) -> int:
    if dac and fft and node == "out":
        return 1

    dac = dac or node == "dac"
    fft = fft or node == "fft"

    return sum(solve(g, neighbor, dac, fft) for neighbor in g.neighbors(node))


def main() -> None:
    data = sys.stdin.read().strip()

    g: nx.DiGraph[str] = nx.DiGraph()
    for line in data.splitlines():
        src, trgs = line.split(": ")

        for trg in trgs.split():
            g.add_edge(src, trg)

    print(solve(g, "svr", False, False))


if __name__ == "__main__":
    main()
