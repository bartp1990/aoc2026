from collections import defaultdict

from helpers import print_answers, read_file


def parse_nodes(inp: str):
    """Parse nodes into a simple dict structure with node id as key and connections in a list in that key."""
    lines = inp.split("\n")

    nodes = defaultdict(list)

    for line in lines:
        i, nodes_raw = line.split("-")
        node_list = list(map(int, nodes_raw.split(",")))
        nodes[int(i)].extend(node_list)

        for j in node_list:
            nodes[j].append(int(i))

    return nodes


def trim_edges(nodes, edges):
    """Given we have found edge nodes, trim these edges so we are left with a smaller grid.
    This way we can work towwards the centre if we keep trimming the grid.
    """
    for e in edges:
        del nodes[e]

    for n in nodes:
        for e in edges:
            if e in nodes[n]:
                nodes[n].remove(e)

    return nodes


def get_edge_nodes(nodes):
    """Corners and edges have fewer connections. This can be used to determine what are the edges of the grid."""
    return [n for n in nodes if len(nodes[n]) in (2, 3)]


def solve(inp: str):
    """Keep trimming edges of the grid until there is only one node left, that is the center."""
    nodes = parse_nodes(inp)

    while len(nodes) > 1:
        edges = get_edge_nodes(nodes)
        nodes = trim_edges(nodes, edges)

    return list(nodes.keys())[0]


if __name__ == "__main__":
    example = read_file("example.txt")

    assert solve(example) == 6

    question_input = read_file("input.txt")
    part1 = solve(question_input)
    print_answers(part1, 0)
