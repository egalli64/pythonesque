"""
CodeEval Detecting Cycles - https://www.codeeval.com/open_challenges/5/

info: http://thisthread.blogspot.com/2017/02/codeeval-detecting-cycles.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(line: str) -> str:
    data = line.split()
    for i in range(len(data) - 1):
        for j in range(i + 1, len(data)):
            if data[i] != data[j]:
                continue

            size = min(j - i, len(data) - j)
            for k in range(1, size):
                if data[i + k] != data[j + k]:
                    size = k
                    break
            return ' '.join(data[i:i + size])
    return ''
