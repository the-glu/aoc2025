from utils import *
ensure_data()

data = rdl(True)

# d = {}
#
# for lp, l in enumerate(data):
#     xp = 0
#     for x in l.split(" "):
#         if x:
#             d[lp, xp] = x
#             xp += 1

# print(d)
#
# tt = 0
#
# for x in range(0, xp):
#     a = int(d[0, x])
#     b = int(d[1, x])
#     c = int(d[2, x])
#     c1 = int(d[3, x])
#     if d[4, x] == "+":
#         tt += a + b + c + c1
#     else:
#         tt += a * b * c * c1
#
# print(tt)


m, mx, my = readmap(data)
tt = 0

vals = []
for y in range(0, my):
    if m[mx - 1, y] != " ":
        action = m[mx - 1, y]

    commit = True
    for x in range(0, mx):
        if m[x, y] != " ":
            commit = False
            break

    if commit:
        print("C", vals, action)
        stt = vals.pop(0)

        for v in vals:
            if action == "*":
                stt *= v
            else:
                stt += v
        tt += stt
        vals = []
    else:
        v = ""
        for x in range(0, mx - 1):
            v += m[x, y]

        vals.append(int(v))

print(tt)
