# Take 5 marks and print total and avg

total = 0

for i in range(5):
    m = int(input("Enter marks :"))
    total += m

print('Total=', total, 'Average=', total // 5)
