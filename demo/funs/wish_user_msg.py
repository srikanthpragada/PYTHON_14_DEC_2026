def wish(user: str, message: str) -> None:
    print(message, user)


# positional args
wish('Kevin', 'Hi')
wish('Andy', 'Hello')

# keyword args
wish(message='Hi', user="Bob")
wish(user='Scott', message='Hi')

# Mixed
wish('Henry', message = "Good Morning")
