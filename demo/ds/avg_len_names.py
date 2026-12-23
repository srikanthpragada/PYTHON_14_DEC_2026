total_length = count = 0

while True:
    name = input("Enter name [end to stop] :")
    if name.lower() == 'end':
        break

    total_length += len(name)
    count += 1

print('Avg. Length :', total_length // count)
