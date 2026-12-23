
nums = []

while True:
    num = int(input("Enter a number [0 to stop] :"))
    if num == 0:
        break

    if num > 0:
        nums.append(num)

for num in nums[::-1]:
    print(num, end = ' ')

