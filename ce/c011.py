"""
CodeEval Lowest Common Ancestor - https://www.codeeval.com/open_challenges/11/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
levels = {'30': 1, '52': 1, '8': 2, '3': 2, '10': 3, '20': 3, '29': 3}
ancestors = {1: '30', 2: '8', 3: '20'}


def solution(line):
    """
    On a hardcoded BST: 30 -> (8 -> (3, 20 -> (10, 29), 52)
    Get the lowest common ancestor of two input nodes
    """
    first, second = line.split()
    return ancestors[min(levels[first], levels[second])]
