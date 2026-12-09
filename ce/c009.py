"""
CodeEval Stack Implementation - https://www.codeeval.com/open_challenges/9/

My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(line: str) -> str:
    """Given a sequence of integers, return the alternated values starting from the last one."""
    data = line.split()
    result = []
    for i in range(-1, -(len(data) + 1), -2):
        result.append(data[i])
    return ' '.join(result)
