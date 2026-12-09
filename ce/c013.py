"""
CodeEval Remove Characters - https://www.codeeval.com/open_challenges/13/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
SEPARATOR = ", "


def solution(line: str) -> str:
    """Remove the specified extra characters from a string"""
    target, extra = line.split(SEPARATOR)
    combed = [c for c in target if c not in extra]
    return ''.join(combed)
