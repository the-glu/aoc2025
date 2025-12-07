from utils import *
ensure_data()

data = rdl()

data = data[0]

def is_valid(s):
    # print("--------------------", s)

    for x in range(1, int(len(s) / 2) + 1):
    # if len(s) % 2 == 1:
    #     return True
    # for x in [int(len(s) / 2)]:
        # print("----------", x)
        bstring =s[0:0+x]

        tstring = bstring
        while len(tstring) < len(s):
            tstring += bstring

        # if len(tstring) > len(s):
        #     continue

        if tstring == s:
            return False

        # all_r = True
        # for spos in range(0, len(s) - x, 1):
        # # for spos in [0]:
        #     print(spos, spos+x, spos +x, spos + x * 2, "----------", s[spos:spos+x], s[spos + x:spos + x * 2])
        #     if s[spos:spos+x] != s[spos + x:spos + x * 2]:
        #         all_r = False
        #         break
        #         # return False
        # if all_r:
        #     return False
    return True

tt = 0
for pids in data.split(","):
    s, e = pids.split("-")

    for r in range(int(s), int(e) + 1):
        # print(r, is_valid(str(r)))
        if not is_valid(str(r)):
            tt += r
            print(s, e, r)


print(tt)
