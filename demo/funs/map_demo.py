def first_char_code(name: str) -> int:
    return ord(name[0])


names = ["Henry", 'Jack', 'Kevin', 'li', 'marShall']

for code in map(first_char_code, names):
    print(code)
