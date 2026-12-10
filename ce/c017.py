"""
CodeEval Sum of integers - https://www.codeeval.com/open_challenges/17/

Info: http://thisthread.blogspot.com/2017/03/codeeval-sum-of-integers.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(line: str) -> int:
    """Get the largest sum of contiguous integers in a line"""
    head, *values = [int(x) for x in line.split(',')]

    result = head
    maybe = head
    for value in values:
        maybe = value if maybe < 0 else maybe + value
        if maybe > result:
            result = maybe

    return result
