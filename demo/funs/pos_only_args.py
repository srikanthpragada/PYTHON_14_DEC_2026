# Positional-only args
def wish(message: str, user: str, /) -> None:
    print(message, user)


# positional args
wish('Hi',"Bob")
#wish(user = 'Tom', message = 'Hello')

