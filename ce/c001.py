"""
CodeEval Fizz Buzz - https://www.codeeval.com/open_challenges/1/

info: http://thisthread.blogspot.com/2017/01/fizz-buzz.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution_plain(line: str) -> str:
    result = []
    x, y, n = map(int, line.split())
    for i in range(1, n + 1):
        fizz_buzz = False
        if i % x == 0:
            fizz_buzz = True
            result.append('F')
        if i % y == 0:
            fizz_buzz = True
            result.append('B')
        if not fizz_buzz:
            result.append(str(i))
        result.append(' ')

    return ''.join(result)


def solution(line: str) -> str:
    x, y, n = map(int, line.split())
    result = [(((i % x == 0) * 'F' + (i % y == 0) * 'B') or '%d' % i) + ' ' for i in range(1, n + 1)]
    return ''.join(result)
