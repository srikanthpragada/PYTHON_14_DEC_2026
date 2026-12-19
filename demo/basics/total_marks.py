# Take marks (max of 10) and print total and avg

total = 0

for i in range(10):
    marks = int(input("Enter marks [0 to stop] :"))
    if marks == 0:
        break

    total += marks

print('Total=', total)
