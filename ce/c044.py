"""
CodeEval Following Integer - https://www.codeeval.com/open_challenges/44/

My repo: https://github.com/egalli64/pythonesque folder ce
Info: http://thisthread.blogspot.com/2017/03/codeeval-following-integer.html
"""
from itertools import permutations
from bisect import insort


def solution(line: str) -> int:
    digits = []
    for c in line:
        if c != '0':
            insort(digits, c)
    while len(digits) <= len(line):
        digits.insert(1, '0')
    result = int(''.join(digits))

    current = int(line)
    for item in permutations(line):
        candidate = int(''.join(item))
        if result > candidate > current:
            result = candidate

    return result
