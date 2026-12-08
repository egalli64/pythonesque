"""
CodeEval Sum of Primes - https://www.codeeval.com/open_challenges/4/

info: http://thisthread.blogspot.com/2017/02/codeeval-sum-of-primes.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""
from itertools import count


def is_prime(value: int, known_primes: list[int]) -> bool:
    if value < 2:
        return False
    if value == 2:
        return True
    if value % 2 == 0:
        return False

    for prime in known_primes:
        if prime * prime > value:
            return True
        elif value % prime == 0:
            return False

    return True


def solution() -> int:
    """Calculate the sum of the first 1000 primes"""

    primes = [2, 3]
    while len(primes) < 1000:
        for i in count(primes[-1] + 2, 2):
            if is_prime(i, primes):
                primes.append(i)
                break

    return sum(primes)
