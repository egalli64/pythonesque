"""
CodeEval Trailing String - https://www.codeeval.com/open_challenges/32/

My repo: https://github.com/egalli64/pythonesque folder ce

Check if tail is actually in the end of target
"""


def solution(line: str) -> int:
    target, tail = line.split(',')
    return 1 if target.endswith(tail) else 0
