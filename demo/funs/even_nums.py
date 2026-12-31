def print_even(start : int, end : int):
    if start % 2 == 1:
        start += 1

    for n in range(start, end + 1, 2):
        print(n, end = ' ')

print_even(10, 20)
print_even(15, 25)


