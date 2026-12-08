"""
CodeEval Longest Common Subsequence - https://www.codeeval.com/open_challenges/6/

info: http://thisthread.blogspot.com/2017/02/codeeval-longest-common-subsequence.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(line: str) -> str:
    ver, hor = line.split(';')
    t = [[0 for j in range(len(hor) + 1)] for i in range(len(ver) + 1)]
    for i in range(len(ver)):
        for j in range(len(hor)):
            t[i + 1][j + 1] = t[i][j] + 1 if ver[i] == hor[j] else max(t[i + 1][j], t[i][j + 1])

    i, j = len(ver), len(hor)
    result = []

    while i > 0 and j > 0:
        if t[i][j] == t[i - 1][j]:
            i -= 1
        elif t[i][j] == t[i][j - 1]:
            j -= 1
        else:
            result.insert(0, ver[i - 1])
            i -= 1
            j -= 1

    return ''.join(result)
