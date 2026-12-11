"""
CodeEval String Searching - https://www.codeeval.com/open_challenges/28/

My repo: https://github.com/egalli64/pythonesque folder ce
"""


def solution(line: str) -> bool:
    """
    Check if the given pattern is a match for the target.
    Only * is accepted, anc could be escaped with a backslash.
    No substr function could be used.
    """
    target, pattern = line.split(',')

    if pattern == '*':
        return True

    pos = 0
    for c in target:
        if pattern[pos] == '*':
            if pos + 1 == len(pattern):
                return True
            if c == pattern[pos + 1]:
                pos += 2
                if pos >= len(pattern):
                    return True
            if c == '*' and pattern[pos + 1] == '\\':
                pos += 3
                if pos >= len(pattern):
                    return True

        elif c == pattern[pos]:
            pos += 1
            if pos == len(pattern):
                return True

        elif c == '*' and pattern[pos] == '\\':
            pos += 2
            if pos >= len(pattern):
                return True

    return False
