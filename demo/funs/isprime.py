def isprime(num: int) -> bool:
    for i in range(2, num // 2 + 1):
        if num % i == 0:
            return False

    return True


print(isprime(10), isprime(19))
