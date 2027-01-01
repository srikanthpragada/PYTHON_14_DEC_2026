def wishall(*names, message = 'Hi'):
    for name in names:
        print(message, name)


wishall('Bob', 'Tom', 'Li')
wishall('Bob', 'Tom', message = 'Hello')
wishall('Bob', 'Tom', 'Mark', 'Jack', message = "Good Morning")


