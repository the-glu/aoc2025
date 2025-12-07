from utils import *
ensure_data()

data = rdl()


fresh_ranges = []
ingers = []

imode = False

for x in data:

    if not x:
        imode = True
    elif not imode:
        s, e = x.split("-")
        fresh_ranges.append((int(s), int(e)))
    else:
        ingers.append(int(x))

print(fresh_ranges)
print(ingers)

def mbase():

    merged = False

    new_fresh = []

    for s, e in sorted(fresh_ranges, key=lambda sss: sss[0]):
        smerged = False
        for p, (os, oe) in enumerate(new_fresh):
            if os <= s <= oe:
                new_fresh[p] = (os, max(oe, e))
                merged = True
                smerged = True
                break
            elif os <= e <= oe:
                new_fresh[p] = (min(os, s), oe)
                merged = True
                smerged = True
                break
        if not smerged:
            new_fresh.append((s, e))

    return new_fresh, merged

print(fresh_ranges)

merged = True
while merged:
    fresh_ranges, merged = mbase()
    print(merged, fresh_ranges)


print(fresh_ranges)


def ifresh(i):
    for s, e in fresh_ranges:
        if s <= i <= e:
            return True

tt = 0
for i in ingers:
    if ifresh(i):
        tt += 1
print(tt)

tt = 0

for s, e in fresh_ranges:
    tt += e - s + 1

print(tt)

for p, (s, e) in enumerate(fresh_ranges):
    for os, oe in fresh_ranges[p+1:]:
        if os <= s <= oe:
            print("???????", s, e, os, oe)
        if os <= e <= oe:
            print("???2????", s, e, os, oe)
