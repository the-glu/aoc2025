import math
from itertools import permutations
from utils import *
ensure_data()

data = rdl()

pos = []
m = {}

lines = []

fist = None
last = None
mx, my = 0, 0

p = 0
for x in data:
    p += 1
    print(p)
    y = x.split(",")
    xx, yy = int(y[0]), int(y[1])
    pos.append((xx, yy))
    mx = max(mx, xx + 1)
    my = max(my, yy + 1)

    m[xx, yy] = "#"

    if not last:
        first = (xx, yy)
    else:
        lines.append((last[0], last[1], xx, yy))

        # if last[0] == xx:
        #     f, t = last[1], yy
        #     if f > t:
        #         f, t = t, f
        #     for yyy in range(f, t):
        #         if (xx, yyy) not in m:
        #             m[xx, yyy] = "@"
        # else:
        #     f, t = last[0], xx
        #     if f > t:
        #         f, t = t, f
        #     for xxx in range(f, t):
        #         if (xxx, yy) not in m:
        #             m[xxx, yy] = "@"

    last = (xx, yy)

lines.append((last[0], last[1], first[0], first[1]))


# if last[0] == first[0]:
#     f, t = last[1], first[1]
#     if f > t:
#         f, t = t, f
#     for yyy in range(f, t):
#         if (first[0], yyy) not in m:
#             m[first[0], yyy] = "@"
# else:
#     f, t = last[0], first[0]
#     if f > t:
#         f, t = t, f
#     for xxx in range(f, t):
#         if (xxx, first[1]) not in m:
#             m[xxx, first[1]] = "@"

# for x in range(0, mx):
#     print(x, mx)
#     for y in range(0, my):
#         if (x, y) not in m:
#             m[x, y] = "."


print(lines)
# printmapr(m, mx + 1, my + 1)


besta = 0

for A, B in permutations(pos, 2):

    mixx = min(A[0], B[0])
    maxx = max(A[0], B[0])
    mixy = min(A[1], B[1])
    maxy = max(A[1], B[1])

    iscrossing = False

    if A == (7, 3) and B == (11, 1) or True:
        # print("WORKING ON")
        #
        # print(A, B)
        # print(mixx, maxx)
        # print(mixy, maxy)
        #
        # print("--")

        for x1, y1, x2, y2 in lines:

            if x1 > x2:
                x1, x2 = x2, x1

            if y1 > y2:
                y1, y2 = y2, y1

            outx = mixx >= x2 or maxx <= x1
            outy = mixy >= y2 or maxy <= y1

            if not outx and not outy:  # If we're inside the rect, we're corssing so something is not painted in our rect
                # print("NO")
                # print(x1, y1, x2, y2)
                iscrossing = True
                break

        if iscrossing:
            continue

        w = abs(A[0] - B[0]) + 1
        h = abs(A[1] - B[1]) + 1

        a = w * h

        if a > besta:
            besta = a

print(besta)

# print(lines)
