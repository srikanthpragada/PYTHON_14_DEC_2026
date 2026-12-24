data = "Mike,Mark,Jack,Dave,Kevin,Peter"
names = data.split(",")
names.sort()

for name in names:
    print(name, end = ' ')

