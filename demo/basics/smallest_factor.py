# Display smallest factor other than 1.
# For prime numbers, display number itself

num = 37

for i in range(2, num//2 + 1):
    if num % i == 0:
        print("Smallest Factor :", i)
        break
else:
    print('Smallest Factor : ', num)



