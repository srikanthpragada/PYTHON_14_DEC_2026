def compare(ls1: list, ls2: list) -> bool:
    for v1, v2 in zip(ls1, ls2):
        if v1 != v2:
            return False

    return True


print(compare([1, 2, 3], [1, 2, 3, 4]))
print(compare([1, 2, 3], [1, 3, 2]))
