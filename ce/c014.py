"""
CodeEval String Permutations - https://www.codeeval.com/open_challenges/14/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from itertools import permutations


def solution(line: str) -> str:
    """Generate a csv string with all possible permutations of the input line sorted in alphabetical order."""
    line = sorted(line)
    result = [''.join(x) for x in permutations(line)]
    return ','.join(result)
