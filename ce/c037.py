"""
CodeEval Pangrams - https://www.codeeval.com/open_challenges/37/

My repo: https://github.com/egalli64/pythonesque folder ce

Check for missing character to make the input a pangram (only standard ASCII chars have to be checked)
"""
from string import ascii_lowercase


def solution(line: str) -> str:
    target = set(line.lower())
    result = []
    for c in ascii_lowercase:
        if c not in target:
            result.append(c)
    return ''.join(result) if result else 'NULL'
