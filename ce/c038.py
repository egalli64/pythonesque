"""
CodeEval String List - https://www.codeeval.com/open_challenges/38/

My repo: https://github.com/egalli64/pythonesque folder ce
Info: http://thisthread.blogspot.com/2017/03/codeeval-string-list.html
"""
from itertools import product


def solution(line: str) -> str:
    n, data = line.split(',')
    letters = sorted(list(set(data)))
    result = letters
    for i in range(int(n) - 1):
        result = [f'{x[0]}{x[1]}' for x in product(result, letters)]
    return ','.join(result)
