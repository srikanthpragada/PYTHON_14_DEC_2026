a = 10
b = a

def hello():
    print('Hello')

hi = hello

print(b, type(b))
print(type(hi))
hello()
hi()



