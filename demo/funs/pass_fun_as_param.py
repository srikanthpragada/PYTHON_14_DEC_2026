def hello(value):
    print(value)


def dotask(task, value):
    task(value)


dotask(print, 'Hello')
dotask(hello, 'Good Morning')
