import math
from itertools import permutations
from utils import *
ensure_data()

data = rdl()

boxes = []
bids = {}

distances = {}
distances_2 = []

for l, x in enumerate(data):
    xx = (tuple(int(y) for y in x.split(",")))

    boxes.append(xx)
    bids[xx] = l


for A, B in permutations(boxes, 2):
    distances[A, B] = math.sqrt((A[0] - B[0]) ** 2 + (A[1] - B[1]) ** 2 + (A[2] - B[2]) ** 2)

    if (B, A) not in distances:
        distances_2.append((A, B, distances[A, B]))

distances_2 = sorted(distances_2, key=lambda d: d[2])

# for tca, tcb, _ in distances_2[:1000]:
for tca, tcb, _ in distances_2:

    s = bids[tca]
    d = bids[tcb]

    for k, v in bids.items():
        if v == d:
            bids[k] = s

    done = True
    b = None
    for v in bids.values():
        if b is None:
            b = v
        if b != v:
            done = False
            break

    if done:
        print(tca, tcb, tca[0] * tcb[0])
        sys.exit(0)

counts = {}

for k in bids.values():
    if k not in counts:
        counts[k] = 0
    counts[k] += 1

print(counts)

c2 = sorted(counts.values())

print(c2)
print(c2[-1] * c2[-2] * c2[-3])
