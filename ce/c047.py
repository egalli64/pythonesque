"""
CodeEval Palindromic Ranges - https://www.codeeval.com/open_challenges/47/

My repo: https://github.com/egalli64/pythonesque folder ce

Assume that a range of integers (base 10) is said interesting if it contains an even number of palindromes.
Given a close interval of integers, get the number of its interesting subintervals.
"""


def is_palindrome(x: int) -> bool:
    if x < 10:
        return True
    elif x < 100:
        return True if x // 10 == x % 10 else False
    elif x < 1000:
        return True if x // 100 == x % 10 else False
    else:
        return False


def is_interesting(beg: int, end: int) -> bool:
    palindromes = 0
    for i in range(beg, end + 1):
        if is_palindrome(i):
            palindromes += 1
    return not (palindromes % 2)


def solution(beg: int, end: int) -> int:
    result = 0
    for i in range(beg, end + 1):
        for j in range(i, end + 1):
            if is_interesting(i, j):
                result += 1
    return result
