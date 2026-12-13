"""
CodeEval Self Describing Numbers - https://www.codeeval.com/open_challenges/40/

My repo: https://github.com/egalli64/pythonesque folder ce
Info: http://thisthread.blogspot.com/2017/03/codeeval-self-describing-numbers.html
"""
from collections import Counter


def solution(line: str) -> bool:
    counter = Counter(map(int, line))
    return all(counter[i] == int(line[i]) for i in range(len(line)))
