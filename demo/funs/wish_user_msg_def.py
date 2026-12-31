def wish(user: str = 'Guest', message: str = 'Hello') -> None:
    print(message, user)


# positional args
wish('Kevin', 'Hi')
wish('Andy')
wish()

# keyword args
wish(message='Hi', user="Bob")
wish(user='Scott')
wish(message='Good Morning')
