"""
CodeEval Jolly Jumpers - https://www.codeeval.com/open_challenges/43/

My repo: https://github.com/egalli64/pythonesque folder ce

Check if the given non-empty sequence is a Jolly Jumper,
meaning: the absolute values of the differences between successive elements take on all possible values 1 through len - 1
"""


def solution(line: str) -> bool:
    size, *data = map(int, line.split())
    if len(data) != size:
        return False

    gaps = set()
    for i in range(1, len(data)):
        gap = abs(data[i] - data[i - 1])
        if gap in gaps:
            return False
        else:
            gaps.add(gap)
    for i in range(1, size):
        if i not in gaps:
            return False
    return True
