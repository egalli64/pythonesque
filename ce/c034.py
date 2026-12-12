"""
CodeEval Number Pairs - https://www.codeeval.com/open_challenges/34/

My repo: https://github.com/egalli64/pythonesque folder ce

Given a sorted list of integers and x, return all the pairs adding up to x in ascending order.
"""
from _bisect import bisect_left


def solution(line: str) -> str:
    data, total = line.split(';')
    data = [int(x) for x in data.split(',')]
    total = int(total)

    result = []
    for i in range(len(data)):
        if data[i] * 2 >= total:
            break
        target = total - data[i]
        j = bisect_left(data, target, i + 1)
        if j != len(data) and data[j] == target:
            result.append((data[i], data[j]))
    if not result:
        return 'NULL'

    return ';'.join('{},{}'.format(x[0], x[1]) for x in result)
