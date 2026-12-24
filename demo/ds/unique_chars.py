st = "programming is fun"

chars = []

for c in st:
    if c not in chars:
        chars.append(c)

print("".join(chars))


