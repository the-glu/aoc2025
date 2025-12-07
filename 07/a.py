from functools import cache
from utils import *
ensure_data()

data = rdl()

m, mx, my = readmap(data)

bpos = []
todo = []
starget = []


for x in range(0, mx):
    for y in range(0, my):
        if m[x, y] == "S":
            bpos.append((x, y))
            todo.append((x, y))


# while todo:
#     x, y = todo.pop(0)
#     m[x, y] = "|"
#
#     x += 1
#
#     t = m.get((x, y))
#
#     if t == ".":
#         if (x, y) not in bpos:
#             bpos.append((x, y))
#             todo.append((x, y))
#     elif t == "^":
#         if (x, y + 1) not in bpos:
#             bpos.append((x, y + 1))
#             todo.append((x, y + 1))
#             if (x, y) not in starget:
#                 starget.append((x, y))
#         if (x, y - 1) not in bpos:
#             bpos.append((x, y - 1))
#             todo.append((x, y - 1))
#             if (x, y) not in starget:
#                 starget.append((x, y))
#
# print(len(starget))
# printmap(m, mx, my)

@cache
def nb_timelines(x, y):

    x += 1
    t = m.get((x, y))

    if t == ".":
        return nb_timelines(x, y)
    elif t == "^":
        return nb_timelines(x, y - 1) + nb_timelines(x, y + 1)
    else:
        return 1

print(nb_timelines(*todo[0]))
