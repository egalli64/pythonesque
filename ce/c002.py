"""
CodeEval Longest Lines - https://www.codeeval.com/open_challenges/2/

info: http://thisthread.blogspot.com/2017/01/codeeval-longest-lines.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(size: int, lines: list[str]) -> str:
    lines.sort(key=len, reverse=True)
    del lines[size:]
    return '\n'.join(lines)
