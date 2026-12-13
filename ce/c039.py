"""
CodeEval Happy Numbers - https://www.codeeval.com/open_challenges/39/

My repo: https://github.com/egalli64/pythonesque folder ce
Info: http://thisthread.blogspot.com/2017/03/codeeval-happy-numbers.html
"""


def next_happy(n: int) -> int:
    result = 0
    while n:
        n, cipher = divmod(n, 10)
        result += cipher * cipher
    return result


def solution(n: int) -> bool:
    explored = set()
    while n != 1:
        if n in explored:
            return False
        explored.add(n)
        n = next_happy(n)
    return True
