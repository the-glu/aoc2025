from utils import *
ensure_data()

data = rdl()


def find_best(bank):

    for v in [9, 8, 7, 6, 5, 4, 3, 2, 1]:
        for p in range(0, len(bank) - 1):
            if bank[p] == str(v):
                print(bank, p, bank[p])
                nbest = max([int(y) for y in bank[p+1:]])
                return v * 10 + nbest


def find_best2(bank, q=12):

    for v in [9, 8, 7, 6, 5, 4, 3, 2, 1]:
        for p in range(0, len(bank) - (q - 1)):
            if bank[p] == str(v):
                print(bank, p, bank[p])
                if q > 1:
                    return v * (10 ** (q - 1)) + find_best2(bank[p+1:], q-1)
                else:
                    return v

tt = 0

for bank in data:
    b = find_best2(bank, 12)
    print(b)
    tt += b

print(tt)
