
code = input("Enter product code :")

if len(code) == 6 and code[:2].isalpha() and code[2:].isdigit():
    print("Valid")
else:
    print('Invalid')

