"""
CodeEval Decimal to Binary - https://www.codeeval.com/open_challenges/27/

My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(s: str) -> str:
    """Given a base 10 integer representation, return its binary representation."""
    return bin(int(s))[2:]
