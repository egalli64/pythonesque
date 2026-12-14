"""
CodeEval Prime Numbers - https://www.codeeval.com/open_challenges/46/

My repo: https://github.com/egalli64/pythonesque folder ce

Generate the list of the primes less than the given positive value.
"""
primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]


def is_prime(number: int) -> bool:
    for prime in primes:
        if prime * prime > number:
            return True
        if number % prime == 0:
            return False

    raise ValueError('Out of bounds')


def solution(target: int) -> list[int]:
    if target <= 2:
        return []

    for i, prime in enumerate(primes):
        if prime >= target:
            return primes[:i]

    for i in range(primes[-1] + 2, target, 2):
        if is_prime(i):
            primes.append(i)
    return primes[:]
