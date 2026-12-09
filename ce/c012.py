"""
CodeEval First Non-Repeated Character - https://www.codeeval.com/open_challenges/12/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from collections import Counter


def solution(line: str) -> str:
    """Find the first non-repeated character in a string"""
    count = Counter(line)
    for c in line:
        if count[c] == 1:
            return c

    raise ValueError('No unique character found!')
