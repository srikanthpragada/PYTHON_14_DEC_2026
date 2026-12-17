# Take a number and check whether it can be divided by 3 or 5

num = int(input("Enter a number :"))

if num % 3 == 0 or num % 5 == 0:
    print('Divisible by 3 or 5')
else:
    print('Not divisible either by 3 or 5')
