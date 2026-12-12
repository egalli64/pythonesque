"""
CodeEval Message Decoding - https://www.codeeval.com/open_challenges/36/

My repo: https://github.com/egalli64/pythonesque folder ce
Info: http://thisthread.blogspot.com/2017/03/codeeval-message-decoding.html
"""
from typing import Generator


def key_generator() -> Generator:
    size = 1
    cur = 0
    while True:
        yield format(cur, '0{}b'.format(size))
        if cur == 2 ** size - 2:
            size += 1
            cur = 0
        else:
            cur += 1


def solution(line: str) -> str:
    mapping = {}
    i = 0
    for key in key_generator():
        if line[i] not in ['0', '1']:
            mapping[key] = line[i]
            i += 1
        else:
            break

    result = []
    while True:
        size = int(line[i:i + 3], 2)
        if size == 0:
            break
        i += 3
        while True:
            chunk = line[i:i + size]
            i += size
            if chunk not in mapping:
                break
            result.append(mapping[chunk])

    return ''.join(result)
