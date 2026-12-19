# Take a number and display whether it is prime using else for loop

num = int(input("Enter a number :"))
for i in range(2, num // 2 + 1):
    if num % i == 0:
        print('No. Not a prime number as it has factor :', i)
        break
else:
    print('Yes. Prime Number!')
