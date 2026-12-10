"""
CodeEval Bit Positions - https://www.codeeval.com/open_challenges/19/

My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(line: str) -> str:
    """Given an integer and two positions 1-based, check if the bits in those positions are the same."""
    n, *bits = map(int, line.split(','))
    b1 = (n >> (bits[0] - 1)) & 1
    b2 = (n >> (bits[1] - 1)) & 1
    return str(b1 == b2).lower()
