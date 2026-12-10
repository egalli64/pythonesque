"""
CodeEval Number of Ones - https://www.codeeval.com/open_challenges/16/

My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(value: int) -> int:
    """Get the number of bits set to 1 in the internal representation of a given integer"""
    return value.bit_count()


def by_hand_solution(value: int) -> int:
    n = abs(value)

    result = 0
    while n:
        result += n & 1
        n >>= 1
    return result
