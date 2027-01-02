def startswithupper(name: str) -> bool:
    return name[0].isupper()


def containsupper(name: str) -> bool:
    for c in name:
        if c.isupper():
            return True

    return False


names = ["Henry", 'Jack', 'Kevin', 'li', 'marShall']

for n in filter(startswithupper, names):
    print(n)

for n in filter(containsupper, names):
    print(n)