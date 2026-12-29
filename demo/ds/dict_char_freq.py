st = "python programming is fun"

freq = {}

for c in set(st):
    cnt = st.count(c)
    if cnt > 1:
        freq[c] = cnt

print(freq)
