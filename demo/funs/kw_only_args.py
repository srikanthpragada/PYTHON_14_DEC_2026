# Keyword-only args
def wish(*, message: str, user: str) -> None:
    print(message, user)


# keyword args
wish(message='Hi', user="Bob")
wish(user='Scott', message='Hi')
