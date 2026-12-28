st = "abc123acdef456"

# Using set comprehension
print(len({c for c in st if c.isalpha()}))

# Creating set with loop and add()
chars = set()
for c in st:
    if c.isalpha():
        chars.add(c)

print(len(chars))
