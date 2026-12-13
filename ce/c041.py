"""
CodeEval Array Absurdity - https://www.codeeval.com/open_challenges/41/

My repo: https://github.com/egalli64/pythonesque folder ce
Given an n-sized tuple containing values in 0 ... n-2 with just one duplicated value.
Find the duplicated value.
"""


def solution(data: tuple) -> int:
    values = set()
    for value in data:
        if value in values:
            return value
        else:
            values.add(value)

    raise ValueError("Unexpected tuple in input")
