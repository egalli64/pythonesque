"""
CodeEval Mth To Last Element - https://www.codeeval.com/open_challenges/10/

My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(line: str) -> str:
    """Get the Mth to the last element"""
    *data, pos = line.split()
    pos = int(pos)
    if pos <= len(data):
        return data[-pos]

    raise ValueError("Index out of range")
