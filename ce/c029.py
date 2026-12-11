"""
CodeEval Unique Elements - https://www.codeeval.com/open_challenges/29/

My repo: https://github.com/egalli64/pythonesque folder ce

Given a sorted list of integers with duplicated, remove the duplicates.
"""


def solution(line: str) -> str:
    data = dict.fromkeys(line.split(','))
    return ','.join(data.keys())


def by_hand(line: str) -> str:
    first, *data = line.split(',')
    result = [first]
    for item in data:
        if item != result[-1]:
            result.append(item)
    return ','.join(result)
