"""
CodeEval Rightmost Char - https://www.codeeval.com/open_challenges/31/

My repo: https://github.com/egalli64/pythonesque folder ce

Find the rightmost position (or -1) of the given character in the target string
"""


def solution(line: str) -> int:
    target, c = line.split(',')
    return target.rfind(c)
