"""
CodeEval Sum of Digits - https://www.codeeval.com/open_challenges/21/

My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(line: str) -> int:
    """Given a positive integer, find the sum of its digits."""
    digits = [int(x) for x in line]
    return sum(digits)
