"""
CodeEval Double Squares - https://www.codeeval.com/open_challenges/33/

My repo: https://github.com/egalli64/pythonesque folder ce

Count how many double squares are for the given input value.
"""
import math


def solution(x: int) -> int:
    result = 0
    for i in range(int(math.sqrt(x // 2)) + 1):
        j = math.sqrt(x - (i * i))
        if j.is_integer():
            result += 1

    return result
