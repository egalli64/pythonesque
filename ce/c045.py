"""
CodeEval Reverse And Add - https://www.codeeval.com/open_challenges/45/

My repo: https://github.com/egalli64/pythonesque folder ce
Given an integer (as string), reverse its digits and add the resulting number to the original one.
Repeat until you get a palindrome.
Return the number of iterations required to get a palindrome, and the result.
"""


def is_palindrome(s: str) -> bool:
    for i in range(len(s) // 2):
        if s[i] != s[-i - 1]:
            return False
    return True


def solution(line: str) -> str:
    count = 0

    while True:
        count += 1
        current = int(line) + int(line[::-1])
        line = str(current)
        if is_palindrome(line):
            return f'{count} {current}'
