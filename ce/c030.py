"""
CodeEval Set Intersection - https://www.codeeval.com/open_challenges/30/

My repo: https://github.com/egalli64/pythonesque folder ce

Given two sorted lists of integer, return their sorted intersection.
"""


def solution(line: str) -> str:
    left, right = [x.split(',') for x in line.split(';')]
    result = [x for x in left if x in right]
    return ','.join(result)
