"""
CodeEval Reverse Words - https://www.codeeval.com/open_challenges/8/

info: http://thisthread.blogspot.com/2017/02/codeeval-reverse-words.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(line: str) -> str:
    return ' '.join(reversed(line.split()))
