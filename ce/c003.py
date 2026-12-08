"""
CodeEval Prime Palindrome - https://www.codeeval.com/open_challenges/3/

info: http://thisthread.blogspot.com/2017/02/codeeval-prime-palindrome.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""


def is_small_prime(value: int) -> bool:
    """Meant for primes below 1000"""
    if value < 2:
        return False
    if value == 2:
        return True
    if value % 2 == 0:
        return False

    for prime in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if prime * prime > value:
            return True
        if value % prime == 0:
            return False

    return True


def solution() -> int:
    """Find the largest prime palindrome below 1000"""
    for candidate in range(999, 100, -2):
        if (candidate // 100 == candidate % 10) and is_small_prime(candidate):
            return candidate

    raise ValueError("Unexpected")
