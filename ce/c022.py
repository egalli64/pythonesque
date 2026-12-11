"""
CodeEval Fibonacci Series - https://www.codeeval.com/open_challenges/22/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
fibonacci = [0, 1, 1, 2, 3, 5, 8, 13]


def solution(line: str) -> int:
    """Given a non-negative integer, return its Fibonacci number."""
    n = int(line)
    if n < len(fibonacci):
        return fibonacci[n]
    while n >= len(fibonacci):
        fibonacci.append(fibonacci[-1] + fibonacci[-2])
    return fibonacci[-1]
