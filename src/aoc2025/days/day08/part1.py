import sys
from math import sqrt

import networkx as nx


def distance(x1: int, y1: int, z1: int, x2: int, y2: int, z2: int) -> float:
    return sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def main() -> None:
    data = sys.stdin.read().strip()

    boxes = [tuple(map(int, line.split(","))) for line in data.splitlines()]

    edges_with_distance = []
    for i, box1 in enumerate(boxes):
        for box2 in boxes[i + 1 :]:
            edges_with_distance.append((distance(*box1, *box2), box1, box2))

    possible_edges = [(box1, box2) for _, box1, box2 in sorted(edges_with_distance)]

    g: nx.Graph[tuple[int, ...]] = nx.Graph()
    g.add_nodes_from(boxes)

    iters = 10 if len(boxes) < 30 else 1000
    for box1, box2 in possible_edges:
        if g.has_edge(box1, box2):
            continue

        g.add_edge(box1, box2)

        iters -= 1
        if iters == 0:
            break

    groups = sorted([len(comp) for comp in nx.connected_components(g)])
    print(groups[-1] * groups[-2] * groups[-3])


if __name__ == "__main__":
    main()
