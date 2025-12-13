from functools import cache

import networkx as nx

G = nx.DiGraph()
for i in open("data/11.txt"):
    source, dest = i.rstrip().split(":")
    source = source.rstrip()
    dest = dest.rstrip().split(" ")[1:]
    for d in dest:
        G.add_edge(source, d)


print("Part 1:", sum([1 for _ in nx.all_simple_paths(G, "you", "out")]))


@cache
def count_paths_dp(source, target):
    if source == target:
        return 1

    count = 0
    for v in G.neighbors(source):
        count += count_paths_dp(v, target)
    return count


if sum([1 for p in nx.all_simple_paths(G, "dac", "out") if "fft" in p]) == 0:
    # If dac to out has no fft that means dac will always come later than fft and we can multiple result of 3 path finds

    print(
        "Part 2:",
        count_paths_dp("svr", "fft")
        * count_paths_dp("fft", "dac")
        * count_paths_dp("dac", "out"),
    )
