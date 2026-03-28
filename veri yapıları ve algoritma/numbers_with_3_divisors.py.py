import math

def is_prime(x):
    if x < 2:
        return False

    for i in range(2, int(math.sqrt(x)) + 1):
        if x % i == 0:
            return False

    return True


def count_divisors(n):
    count = 0

    for i in range(2, int(math.sqrt(n)) + 1):
        if is_prime(i):
            count += 1

    return count


n = 400
print("Answer:", count_divisors(n))