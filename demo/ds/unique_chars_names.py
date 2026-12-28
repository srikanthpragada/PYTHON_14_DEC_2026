names = ['Scott' , 'Jason', 'Tom', 'Jhon', 'Bob']

uchars = set()
for n in names:
    uchars = uchars | set(n)


print(uchars)