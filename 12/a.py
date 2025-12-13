from utils import *
ensure_data()

data = rdl()

tt = 0

for l in data:
    if "x" in l:
        d, q = l.split(": ")
        x, y = d.split("x")
        qty = q.split(" ")

        s = int(x) * int(y)

        mreq = 0
        mireq = 0

        for pq, q in enumerate(qty):
            mreq += int(q) * 9 - (2 if pq in [1, 2, 4, 5] else 3)
            mireq += int(q) * 9

        if mireq <= s:
            tt += 1
            continue

        if mreq > s:
            continue
        print("todo")


print(tt)
