from utils import *
ensure_data()

data = rdl()


pos = 50
p = 0

for l in data:
    d = l[0]
    dd = int(l[1:])

    # if d == "L":
    #     dd = -dd

    for x in range(dd):
        # pos += dd
        pos += 1 if d == "R" else -1
        pos = pos % 100
        print(pos)
        if pos == 0:
            p += 1

print(p)
