"""
CodeEval Multiples of a Number - https://www.codeeval.com/open_challenges/18/

My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(line: str) -> int:
    target, base = map(int, line.split(','))
    result = base
    while target > result:
        result += base
    return result
