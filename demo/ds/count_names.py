
names = []

while True:
    name = input("Enter name [end to stop] :")
    if name.lower() == 'end':
        break

    names.append(name)


for name in sorted(set(names)):
    print(f"{name} - {names.count(name)}")

