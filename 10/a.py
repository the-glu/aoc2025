from utils import *
ensure_data()

data = rdl()

machines = []

for x in data:
    xx = x.split(" ")

    l = xx[0][1:-1]
    btns = []
    for b in xx[1:-1]:
        bi = b[1:-1].split(",")
        btns.append([int(bbbb) for bbbb in bi])

    j = [int(xxxx) for xxxx in xx[-1][1:-1].split(",")]

    machines.append((l, btns, j))

# print(machines)
#
# import networkx as nx
#
# def compute_graph(l, btns, _):
#
#     computed = []
#     todo = []
#
#     todo.append("." * len(l))
#
#     g = nx.DiGraph()
#
#     while todo:
#         p = todo.pop(0)
#         computed.append(p)
#
#         for b in btns:
#             new_p = ""
#
#             for ppos, pv in enumerate(p):
#                 if ppos in b:
#                     new_p += "#" if pv == "." else "."
#                 else:
#                     new_p += pv
#
#             # print(p, b, new_p)
#
#             g.add_edge(p, new_p, btns=b)
#
#             if new_p not in computed and new_p not in todo:
#                 todo.append(new_p)
#
#     return g
#
#
#
# tt = 0
# for m in machines:
#     g = compute_graph(*m)
#     tt += nx.shortest_path_length(g, source="." * len(m[0]), target=m[0])
#
# print(tt)

tt = 0
for m in machines:

    results = {}

    nbb = len(m[1])

    for x in range(0, 2 ** nbb):
        ab = "00000000000000000000000000" + str(bin(x))[2:]
        ab = ab[-nbb:]

        lights = [0] * len(m[0])

        bps = []

        for bp, b in enumerate(ab):
            if b == "1":
                bps.append(bp)
                for t in m[1][bp]:
                    lights[t] = 1 - lights[t]

        lights = "".join([str(l) for l in lights])

        if lights not in results:
            results[lights] = []

        results[lights].append(bps)

    # print(results["".join(["1" if l == "#" else "0" for l in m[0]])])

    cache = {}
    def recufinder(tjouls):

        ckey = ",".join([str(x) for x in tjouls])

        if ckey in cache:
            return cache[ckey]

        def _recufinder():
            d = True

            for j in tjouls:
                if j < 0:
                    return 999999999999999
                if j > 0:
                    d = False

            if d:
                return 0

            wanted_lights = "".join(["1" if j % 2 == 1 else "0" for j in tjouls])
            best = 99999999999999

            if wanted_lights not in results:
                return 999999999

            for to_press in results[wanted_lights]:

                # print(to_press)
                #
                # print(tjouls)

                new_wanted_jouls = tjouls[::]

                for b in to_press:
                    for p in m[1][b]:
                        new_wanted_jouls[p] -= 1


                for p in range(0, len(new_wanted_jouls)):
                    new_wanted_jouls[p] /= 2

                # print(new_wanted_jouls)

                best = min(best, 2 * recufinder(new_wanted_jouls) + len(to_press))
            return best

        r = _recufinder()

        cache[ckey] = r
        return r

    print(m)
    tt += recufinder(m[2])


print(tt)
