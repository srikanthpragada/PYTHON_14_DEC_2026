def ispositive(n : int) -> bool:
    return n > 0

nums = [10, -5, -3, 9, 20]

for n in filter(ispositive, nums):
    print(n)


