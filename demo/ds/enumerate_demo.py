
ls = [10, 20, 30]

idx = 0
for n in ls:
    print(idx, n)
    idx += 1


for idx, v in enumerate(ls, start = 1):
    print(idx, v)
