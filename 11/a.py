from utils import *
ensure_data()

data = rdl()

import networkx as nx

g = nx.DiGraph()

edges = {}

for x in data:
    y = x.split(": ")
    edges[y[0]] = y[1].split(" ")
    for t in y[1].split(" "):
        g.add_edge(y[0], t)

print(g)
# print(len(list(nx.all_simple_paths(g, "you", "out"))))
# print(len(list(nx.all_simple_paths(g, "svr", "out"))))

# tt = 0
# for p in nx.all_simple_paths(g, "svr", "out"):
#     print(p)
#     if "dac" in p and "fft" in p:
#         tt += 1
#
# print(tt)

# print(len(list(nx.all_simple_paths(g, "svr", "dac"))))
# print(len(list(nx.all_simple_paths(g, "dac", "fft"))))
# print(len(list(nx.all_simple_paths(g, "fft", "out"))))

# print(len(list(nx.shortest_simple_paths(g, "svr", "fft"))))
# print(len(list(nx.shortest_simple_paths(g, "fft", "dac"))))
# print(len(list(nx.shortest_simple_paths(g, "dac", "out"))))

from functools import cache

@cache
def c(p, t):
    if p == t:
        return 1
    tt = 0
    # print(p)
    for t2 in g.edges(p):
        # print(p, "->", t2[1])
        tt += c(t2[1], t)

    return tt

print(c("svr", "fft") * c("fft", "dac") * c("dac", "out"))

