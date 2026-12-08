"""
CodeEval Prefix Expressions - https://www.codeeval.com/open_challenges/7/

info: http://thisthread.blogspot.com/2017/02/codeeval-prefix-expressions.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""
mapping = {'+': lambda r, v: r + v, '*': lambda r, v: r * v, '/': lambda r, v: r / v}


def solution(line: str) -> int:
    data = line.split()
    i = len(data) // 2
    result = float(data[i])
    for op, value in zip(reversed(data[0:i]), data[i + 1:]):
        result = mapping[op](result, int(value))
    return int(result)
