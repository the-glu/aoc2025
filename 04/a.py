from utils import *
ensure_data()

data = rdl()

m, mx, my = readmap(data)

printmap(m, mx, my)

tt = 0

didr = True

while didr:
    didr = False
    for x in range(0, mx):
        for y in range(0, my):
            if m[x, y] == "@":
                ta = 0
                for ax, ay in around(x, y):
                    if m.get((ax, ay)) == "@":
                        ta += 1
                print(x, y, ta)

                if ta < 4:
                    tt += 1
                    didr = True
                    m[x, y] = "."
print(tt)
